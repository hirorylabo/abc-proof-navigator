#!/usr/bin/env python3
"""Import the IUT prior-art registry from a specific Git commit, without network access."""

import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

import yaml

from validate import StrictLoader, load_validators

SOURCE = "source/hirorylabo-iut-proof-explorer"
REGISTRY = "prior-art/registry.tsv"
COLUMNS = ["repo", "branch", "checked_sha", "checked_date", "license", "toolchain", "base", "reuse", "topics"]
ROOT = Path(__file__).resolve().parents[1]


def read_rows(checkout, commit):
    if not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", commit):
        raise ValueError("supply the full Git commit ID of the IUT Proof Explorer snapshot")
    object_type = subprocess.run(["git", "-C", str(checkout), "cat-file", "-t", commit],
                                 check=True, capture_output=True, encoding="utf-8")
    if object_type.stdout.strip() != "commit":
        raise ValueError("the registry revision must identify a commit object")
    # Read committed bytes even if the working tree is dirty or on another branch.
    result = subprocess.run(["git", "-C", str(checkout), "show", f"{commit}:{REGISTRY}"],
                            check=True, capture_output=True, encoding="utf-8")
    numbered = ((i, line) for i, line in enumerate(result.stdout.splitlines(), 1)
                if line.strip() and not line.startswith("#"))
    if next(numbered, (0, ""))[1].split("\t") != COLUMNS:
        raise ValueError(f"{REGISTRY}: unexpected header")
    for number, line in numbered:
        fields = next(csv.reader([line], delimiter="\t"))
        if len(fields) != len(COLUMNS) or not all(fields):
            raise ValueError(f"{REGISTRY}:{number}: missing or extra fields")
        yield number, dict(zip(COLUMNS, fields))


def source_changes(source_dir, rows, commit, validator):
    by_repo = {}
    for path in sorted(source_dir.glob("*.yaml")):
        record = yaml.load(path.read_text(encoding="utf-8"), Loader=StrictLoader)
        repo = record["locator"].get("repo")
        if repo:
            key = repo.casefold()
            if key in by_repo:
                raise ValueError(f"more than one source record for {repo}")
            by_repo[key] = (path, record)

    seen = set()
    changes = {}
    for line, row in rows:
        repo = row["repo"]
        key = repo.casefold()
        if key in seen:
            raise ValueError(f"{REGISTRY}:{line}: duplicate repository {repo}")
        seen.add(key)
        if key in by_repo:
            path, record = by_repo[key]
        else:
            slug = re.sub(r"[^a-z0-9]+", "-", key).strip("-")
            path = source_dir / f"{slug}.yaml"
            if path.exists() or path in changes:
                raise ValueError(f"{REGISTRY}:{line}: source filename collision: {path.name}")
            record = {
                "id": f"source/{slug}", "kind": "repository", "label": repo,
                "locator": {"url": f"https://github.com/{repo}", "repo": repo},
                "origin": "IUT Proof Explorer prior-art registry (see registry for the original row).",
                "retrieval": {"status": "unverified"},
                "publication": [{"value": "unknown", "as_of": row["checked_date"],
                                 "method": "The registry row makes no publication assessment.",
                                 "checked_by": "IUT registry importer"}],
            }

        provenance = {"source": SOURCE, "commit": commit, "path": REGISTRY, "line": line,
                      **{col: row[col] for col in COLUMNS if col not in ("repo", "topics")},
                      "topics": row["topics"].split(",")}
        updated = {**record, "registry": provenance}
        errors = list(validator.iter_errors(updated))
        if errors:
            raise ValueError(f"{REGISTRY}:{line}: {repo}: {errors[0].message}")
        if updated != record:
            # Keep hand-written formatting on records receiving their first registry entry.
            if path.exists() and "registry" not in record:
                body = path.read_text(encoding="utf-8").rstrip("\n") + "\n" + dump({"registry": provenance})
            else:
                body = dump(updated)
            changes[path] = body

    if not seen:
        raise ValueError(f"{REGISTRY}: empty registry")
    return changes, len(seen)


def dump(record):
    return yaml.safe_dump(record, allow_unicode=True, sort_keys=False, width=100)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, help="local clone of hirorylabo/iut-proof-explorer")
    parser.add_argument("commit", help="full commit containing the registry")
    parser.add_argument("--check", action="store_true", help="report differences without writing")
    args = parser.parse_args()
    try:
        changes, count = source_changes(ROOT / "data/source", read_rows(args.checkout, args.commit),
                                        args.commit, load_validators(ROOT / "schemas")["source"])
        if not args.check:
            for path, body in changes.items():
                with NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as f:
                    f.write(body)
                Path(f.name).replace(path)
        print(f"{count} registry rows, {len(changes)} source records {'differ' if args.check else 'updated'}")
        return int(args.check and bool(changes))
    except (OSError, ValueError, KeyError, yaml.YAMLError, subprocess.CalledProcessError) as error:
        sys.stderr.write(f"Registry import failed: {error}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
