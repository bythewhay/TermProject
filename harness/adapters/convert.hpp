#include <map>
#include <string>
#include <tuple>
#include <type_traits>
#include <utility>
#include <vector>

// Value conversion between a tool's C++ types and the harness's. Rules apply recursively and
// follow C++ static_cast semantics (narrowing stays narrowing); anything else is a compile error.
namespace adapt {

template <class To, class From>
To convert(const From&);

namespace detail {

template <class To, class From>
struct dependent_false : std::false_type {};

template <class To, class From>
struct Converter {
    static To apply(const From&) {
        static_assert(dependent_false<To, From>::value, "adapt::convert: no conversion rule for these types");
        return To();
    }
};

template <class B, class A>
struct Converter<std::vector<B>, std::vector<A>> {
    static std::vector<B> apply(const std::vector<A>& from) {
        std::vector<B> out;
        out.reserve(from.size());
        for (A e : from) out.push_back(convert<B, A>(e));
        return out;
    }
};

template <class... Bs, class... As>
struct Converter<std::tuple<Bs...>, std::tuple<As...>> {
    static_assert(sizeof...(Bs) == sizeof...(As), "adapt::convert: tuple arity differs");
    template <std::size_t... I>
    static std::tuple<Bs...> each(const std::tuple<As...>& from, std::index_sequence<I...>) {
        return std::tuple<Bs...>(convert<Bs, As>(std::get<I>(from))...);
    }
    static std::tuple<Bs...> apply(const std::tuple<As...>& from) {
        return each(from, std::index_sequence_for<As...>{});
    }
};

template <class K2, class V2, class K1, class V1>
struct Converter<std::map<K2, V2>, std::map<K1, V1>> {
    static std::map<K2, V2> apply(const std::map<K1, V1>& from) {
        std::map<K2, V2> out;
        for (const auto& kv : from) out.emplace(convert<K2, K1>(kv.first), convert<V2, V1>(kv.second));
        return out;
    }
};

}  // namespace detail

template <class To, class From>
To convert(const From& from) {
    if constexpr (std::is_same<To, From>::value) {
        return from;
    } else if constexpr ((std::is_arithmetic<To>::value || std::is_same<To, bool>::value) &&
                         (std::is_arithmetic<From>::value || std::is_same<From, bool>::value)) {
        return static_cast<To>(from);
    } else {
        return detail::Converter<To, From>::apply(from);
    }
}

}  // namespace adapt
