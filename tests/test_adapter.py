import pytest

from transpile_study.shared.adapter import (
    CONVERT_HPP, AdapterError, Param, Signature, assemble_adapted, find_signature, parse_signature,
    value_type, wrapper,
)
from transpile_study.shared.cpp import cpp_harness, evaluate_cpp


def test_parse_signature_splits_only_top_level_commas():
    sig = parse_signature("std::map<std::string,long> f(std::tuple<long, long> t, std::vector<std::vector<long>> grid)")
    assert sig == Signature("std::map<std::string,long>", "f",
                            [Param("std::tuple<long, long>", "t"), Param("std::vector<std::vector<long>>", "grid")])


def test_find_signature_in_py2many_output():
    code = "#include <map>  // NOLINT\n\ninline std::map<int, int> freq_count(std::vector<int>& list1) {\nreturn {};\n}\n"
    assert find_signature(code, "freq_count") == Signature("std::map<int, int>", "freq_count", [Param("std::vector<int>&", "list1")])


def test_find_signature_with_auto_return_and_humaneval_x_style():
    assert find_signature("inline auto pair(int a, std::string s) {\nreturn 1;\n}", "pair").return_type == "auto"
    hx = "using namespace std;\n#include<algorithm>\nvector<vector<int>> get_row(vector<vector<int>> lst, int x){\n"
    assert find_signature(hx, "get_row").params == [Param("vector<vector<int>>", "lst"), Param("int", "x")]


def test_find_signature_raises_when_missing():
    with pytest.raises(AdapterError, match="no_definition"):
        find_signature("int g(int x) { return x; }", "f")


@pytest.mark.parametrize("t, v", [("const std::vector<int>&", "std::vector<int>"), ("std::string&&", "std::string"), ("int", "int")])
def test_value_type(t, v):
    assert value_type(t) == v


def test_wrapper_text():
    h = parse_signature("long count(std::vector<long> xs)")
    t = find_signature("inline int count(std::vector<int>& lst) {\n}", "count")
    assert wrapper(h, t) == (
        "long count(std::vector<long> p0) {\n"
        "    using namespace tool;\n"
        "    std::vector<int> a0 = adapt::convert<std::vector<int>>(p0);\n"
        "    return adapt::convert<long>(tool::count(a0));\n"
        "}\n")


def test_auto_parameter_is_passed_through():
    assert "    auto a0 = p0;\n" in wrapper(parse_signature("long f(long x)"), parse_signature("auto f(auto x)"))


def test_assemble_adapted_layout():
    gen = "#include <vector>\ninline int f(std::vector<int>& v) {\nreturn v[0];\n}\n"
    tu = assemble_adapted(gen, "f", "long f(std::vector<long> v)", "HARNESS")
    order = ["#include <vector>", "namespace tool {", "inline int f(", "}  // namespace tool",
             "namespace adapt", "long f(std::vector<long> p0) {", "HARNESS"]
    assert [tu.index(s) for s in order] == sorted(tu.index(s) for s in order)


def test_arity_mismatch_raises():
    with pytest.raises(AdapterError, match="arity_mismatch"):
        assemble_adapted("inline int f(int a, int b) {\nreturn a;\n}", "f", "long f(long a)", "H")


HP = "#include<assert.h>\n#include<bits/stdc++.h>\n{sig} {{\n"


@pytest.mark.sandbox
def test_convert_rules(sandbox, cfg):
    prog = CONVERT_HPP.read_text() + """
#include <cassert>
int main() {
    assert((adapt::convert<std::vector<int>>(std::vector<long>{1, 2}) == std::vector<int>{1, 2}));
    assert((adapt::convert<std::tuple<long, std::string>>(std::make_tuple(3, std::string("a"))) == std::make_tuple(3L, std::string("a"))));
    assert((adapt::convert<std::map<long, long>>(std::map<int, int>{{1, 2}}) == std::map<long, long>{{1, 2}}));
    assert(adapt::convert<int>(1099511627777L) == static_cast<int>(1099511627777L));   // narrows like C++, never widens
    assert(adapt::convert<float>(0.5) == 0.5f);
}
"""
    assert evaluate_cpp(sandbox, cfg, prog).outcome == "pass"


@pytest.mark.sandbox
def test_adapted_py2many_style_function_passes_the_harness(sandbox, cfg):
    gen = "#include <vector>\ninline int smallest_num(std::vector<int>& xs) {\nint m = xs[0];\nfor (auto x : xs) if (x < m) m = x;\nreturn m;\n}\n"
    sig = "long smallest_num(std::vector<long> xs)"
    tests = "}\nint main() {\n    auto candidate = ::smallest_num;\n    assert(candidate((std::vector<long>({(long)10, (long)20, (long)1}))) == (1));\n}\n"
    tu = assemble_adapted(gen, "smallest_num", sig, cpp_harness(HP.format(sig=sig), tests))
    assert evaluate_cpp(sandbox, cfg, tu, cfg["cpp"]["py2many_flags"]).outcome == "pass"


@pytest.mark.sandbox
def test_entry_point_named_like_a_std_algorithm(sandbox, cfg):
    # py2many-style body calls std::count inside a function named count (fails under a #define rename)
    gen = "#include <algorithm>\n#include <vector>\ninline int count(std::vector<bool>& xs) {\nreturn std::count(xs.begin(), xs.end(), true);\n}\n"
    sig = "long count(std::vector<bool> lst)"
    tests = ("}\nint main() {\n    auto candidate = ::count;\n"
             "    assert(candidate((std::vector<bool>({(bool)true, (bool)false, (bool)true}))) == (2));\n}\n")
    tu = assemble_adapted(gen, "count", sig, cpp_harness(HP.format(sig=sig), tests))
    assert evaluate_cpp(sandbox, cfg, tu).outcome == "pass"


@pytest.mark.sandbox
def test_tool_name_may_differ_from_the_harness_name(sandbox, cfg):   # HumanEval_23: Python strlen, C++ string_length
    gen = "#include <string>\ninline int strlen(std::string& s) {\nreturn s.size();\n}\n"
    sig = "long string_length(std::string string)"
    tests = '}\nint main() {\n    auto candidate = ::string_length;\n    assert(candidate(("abc")) == (3));\n}\n'
    tu = assemble_adapted(gen, "strlen", sig, cpp_harness(HP.format(sig=sig), tests))
    assert evaluate_cpp(sandbox, cfg, tu).outcome == "pass"


def test_wrapper_renames_parameters_and_opens_the_tool_namespace():
    h = parse_signature("std::string flip_case(std::string string)")
    t = find_signature("using namespace std;\nstring filp_case(string str){\n", "filp_case")
    text = wrapper(h, t)
    assert text.startswith("std::string flip_case(std::string p0) {\n    using namespace tool;\n")
    assert "string a0 = adapt::convert<string>(p0);" in text
