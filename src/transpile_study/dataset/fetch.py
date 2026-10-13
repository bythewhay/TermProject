"""Download the pinned upstream benchmarks into data/raw/.

Outputs (all regenerable, gitignored):
    data/raw/multipl-e/{humaneval-cpp,mbpp-cpp}.jsonl
    data/raw/humaneval/openai_humaneval.jsonl
    data/raw/mbpp/{sanitized,full}.jsonl           (all splits, with a "split" field)
    data/raw/humaneval-x/cpp.jsonl                 (C++ reference solutions; harness validation only)
    data/raw/multipl-e-src/<path>/*.py             (typed Python originals from GitHub)
    data/raw/sources.json                          (revisions, row/file counts, sha256)

Downloaded files are only read as data; nothing fetched here is ever executed.
"""

import hashlib
import io
import json
import tarfile
from datetime import datetime, timezone
from pathlib import Path

import httpx
import yaml
from datasets import load_dataset


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_jsonl(rows, path: Path) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with path.open("w", encoding="utf-8", newline="\n") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            n += 1
    return n


def _fetch_hf(name: str, src: dict, raw_dir: Path, force: bool) -> list[dict]:
    splits = src["split"] if isinstance(src["split"], list) else [src["split"]]
    records = []
    for config in src["configs"]:
        out = raw_dir / name.replace("_", "-") / f"{config}.jsonl"
        if out.exists() and not force:
            print(f"  skip {out} (exists)")
        else:
            print(f"  {src['repo']} [{config}] @ {src['revision'][:10]}")
            rows = []
            for split in splits:
                ds = load_dataset(src["repo"], config, split=split, revision=src["revision"])
                for row in ds:
                    rows.append({**row, "split": split} if len(splits) > 1 else row)
            _write_jsonl(rows, out)
        records.append({
            "source": "huggingface",
            "repo": src["repo"],
            "revision": src["revision"],
            "config": config,
            "splits": splits,
            "file": out.as_posix(),
            "rows": sum(1 for _ in out.open(encoding="utf-8")),
            "sha256": _sha256(out),
        })
    return records


def _fetch_hf_files(name: str, src: dict, raw_dir: Path, force: bool) -> list[dict]:
    records = []
    for file in src["files"]:
        # data/cpp/data/humaneval.jsonl -> data/raw/humaneval-x/cpp.jsonl
        out = raw_dir / name.replace("_", "-") / f"{Path(file).parts[1]}.jsonl"
        if out.exists() and not force:
            print(f"  skip {out} (exists)")
        else:
            url = f"https://huggingface.co/datasets/{src['repo']}/resolve/{src['revision']}/{file}"
            print(f"  {url}")
            resp = httpx.get(url, follow_redirects=True, timeout=120)
            resp.raise_for_status()
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(resp.content)
        records.append({
            "source": "huggingface",
            "repo": src["repo"],
            "revision": src["revision"],
            "path": file,
            "file": out.as_posix(),
            "rows": sum(1 for _ in out.open(encoding="utf-8")),
            "sha256": _sha256(out),
        })
    return records


def _fetch_github(src: dict, raw_dir: Path, force: bool) -> list[dict]:
    out_root = raw_dir / "multipl-e-src"
    wanted = [p.rstrip("/") for p in src["paths"]]
    if all((out_root / Path(p).name).is_dir() for p in wanted) and not force:
        print(f"  skip {out_root} (exists)")
    else:
        url = f"https://github.com/{src['repo']}/archive/{src['commit']}.tar.gz"
        print(f"  {url}")
        resp = httpx.get(url, follow_redirects=True, timeout=120)
        resp.raise_for_status()
        with tarfile.open(fileobj=io.BytesIO(resp.content), mode="r:gz") as tar:
            for member in tar.getmembers():
                # Archive paths look like "<repo>-<commit>/datasets/mbpp-typed/x.py".
                rel = member.name.split("/", 1)[-1]
                match = next((p for p in wanted if rel.startswith(p + "/")), None)
                if match is None or not member.isfile() or not rel.endswith(".py"):
                    continue
                dest = out_root / Path(match).name / Path(rel).relative_to(match)
                dest.parent.mkdir(parents=True, exist_ok=True)
                # extractfile() reads bytes only; no links, permissions or paths from the archive are applied.
                dest.write_bytes(tar.extractfile(member).read())

    records = []
    for p in wanted:
        d = out_root / Path(p).name
        files = sorted(d.rglob("*.py"))
        digest = hashlib.sha256()
        for f in files:
            digest.update(f.relative_to(d).as_posix().encode())
            digest.update(f.read_bytes())
        records.append({
            "source": "github",
            "repo": src["repo"],
            "commit": src["commit"],
            "path": p,
            "dir": d.as_posix(),
            "files": len(files),
            "sha256": digest.hexdigest(),
        })
    return records


def fetch(config_path: str = "configs/datasets.yaml", raw_dir: str = "data/raw", force: bool = False) -> None:
    cfg = yaml.safe_load(Path(config_path).read_text(encoding="utf-8"))
    raw = Path(raw_dir)
    raw.mkdir(parents=True, exist_ok=True)

    records = []
    for name, src in cfg["huggingface"].items():
        print(f"[hf] {name}")
        records += _fetch_hf(name, src, raw, force)
    for name, src in cfg.get("huggingface_files", {}).items():
        print(f"[hf-files] {name}")
        records += _fetch_hf_files(name, src, raw, force)
    for name, src in cfg["github"].items():
        print(f"[github] {name}")
        records += _fetch_github(src, raw, force)

    manifest = {
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "config": config_path,
        "sources": records,
    }
    (raw / "sources.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    print("\nSummary:")
    for r in records:
        what = r.get("config") or r.get("path")
        count = f"{r['rows']} rows" if "rows" in r else f"{r['files']} files"
        print(f"  {r['repo']:<32} {what:<40} {count}")
