#!/usr/bin/env python3
"""Check Navigator's IUT references against committed files in a local Git repository.

This is an offline source cross-check. It never evaluates the checkout's code.
A matching declaration spelling is not a Lean elaboration or an axiom audit.
"""

import argparse
import json
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import yaml

from import_iut_registry import ROOT, SOURCE, read_rows, source_changes
from validate import load_records, load_validators


def check_references(records, pin, read):
    """Check current IUT source pointers, leaving other projects' revisions alone."""
    if pin not in records["track/iut"]["provenance"]:
        raise ValueError("track/iut: provenance does not identify the source revision")
    toolchain = read("lean-toolchain").strip()
    packages = {p["name"].strip("«»"): p.get("rev")
                for p in json.loads(read("lake-manifest.json"))["packages"]}
    names = attempts = 0
    for rid, record in records.items():
        if rid.startswith("attempt/") and SOURCE in record.get("verification", []):
            if pin not in record["reproduce"]:
                raise ValueError(f"{rid}: reproduction points to a different IUT revision")
            attempts += 1
        if not rid.startswith("formalization/") or record["repo"] != SOURCE:
            continue
        if record["commit"] != pin:
            raise ValueError(f"{rid}: different IUT commit")
        if record.get("toolchain") != toolchain:
            raise ValueError(f"{rid}: toolchain differs from lean-toolchain")
        pins = record.get("library_pins", {})
        if "mathlib" not in pins or any(packages.get(k) != v for k, v in pins.items()):
            raise ValueError(f"{rid}: library pins differ from lake-manifest.json")
        files = record.get("files", [])
        text = "\n".join(read(path) for path in files)
        for name in record["declarations"]:
            # Namespace blocks and qualified declarations have different spellings.
            leaf = re.escape(name.split(".")[-1])
            if not re.search(rf"^\s*(?:theorem|lemma|def)\s+(?:[\w.']+\.)?{leaf}(?=\s|:)", text, re.M):
                raise ValueError(f"{rid}: declaration spelling missing for {name} in {files}")
            names += 1
    if not names:
        raise ValueError("no IUT declarations checked")
    return names, attempts


def check_snapshot(checkout):
    issues = []
    loaded, _ = load_records(ROOT, issues)
    if issues:
        raise ValueError(str(issues[0]))
    records = {rid: doc for rid, (_, doc) in loaded.items()}
    pin = records[SOURCE]["locator"]["commit"]
    changes, count = source_changes(ROOT / "data/source", read_rows(checkout, pin), pin,
                                    load_validators(ROOT / "schemas")["source"])
    if changes:
        raise ValueError(f"{len(changes)} registry entries differ, run import_iut_registry.py")

    @lru_cache(maxsize=None)
    def read(path):
        blob = f"{pin}:{path}"
        result = subprocess.run(["git", "-C", str(checkout), "cat-file", "blob", blob],
                                capture_output=True, encoding="utf-8")
        if result.returncode:
            raise ValueError(f"cannot read {blob}")
        return result.stdout

    names, attempts = check_references(records, pin, read)
    print(f"OK: IUT {pin}, {count} registry rows, {names} declaration spellings, "
          f"{attempts} attempt references. Source check only.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, help="IUT Proof Explorer Git checkout")
    try:
        check_snapshot(parser.parse_args().checkout)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, yaml.YAMLError) as exc:
        sys.exit(f"IUT source check failed: {exc}")
