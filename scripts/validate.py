#!/usr/bin/env python3
"""Validate the ABC Proof Navigator records and documentation links.

Usage:
    python3 scripts/validate.py [--root DIR] [--no-links]

Checks, in order:
  1. Layout: every record is data/<type>/<slug>.yaml, with <type> one of TYPES.
  2. YAML, read strictly: only true/false are booleans, dates stay strings,
     duplicate and non-string keys are errors.
  3. Identity: the record's id is "<type>/<slug>", matching its path.
  4. JSON Schema (draft 2020-12) from schemas/<type>.schema.json.
  5. References: every string that has the form of a record id names an
     existing record.
  6. Policy rules from RESEARCH_POLICY.md section 5 (evidence for statuses and
     logical edges, audits behind kernel-level statuses, contradictory
     statuses, date order).
  7. Relative links in Markdown files resolve inside the repository.

Exit status: 0 without errors, 1 with errors, 2 when a dependency is missing.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote

try:
    import yaml
    from jsonschema import Draft202012Validator
    from referencing import Registry, Resource
except ImportError as exc:  # pragma: no cover - exercised only without dependencies
    sys.stderr.write(
        f"missing dependency {exc.name!r}; run: python3 -m pip install -r requirements.txt\n"
    )
    sys.exit(2)

TYPES = (
    "track",
    "claim",
    "source",
    "dependency",
    "formalization",
    "audit",
    "task",
    "attempt",
)
SLUG = r"[a-z0-9]+(?:[-.][a-z0-9]+)*"
ID_RE = re.compile(rf"^({'|'.join(TYPES)})/{SLUG}$")
SLUG_RE = re.compile(rf"^{SLUG}$")

STANDARD_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
KERNEL_LEVEL = frozenset({"conditional-proof", "kernel-checked", "independently-reproduced"})
LOGICAL_KINDS = frozenset({"implies", "conditionally-implies", "equivalent", "uses"})
# Mathematical statuses that may not hold at the same time (both without "until").
CONTRADICTORY = (
    frozenset({"established-theorem", "refuted"}),
    frozenset({"established-theorem", "disputed"}),
    frozenset({"established-theorem", "conjecture"}),
    frozenset({"refuted", "conjecture"}),
)
# Statuses that can be recorded without evidence; everything else needs evidence.
NO_EVIDENCE_NEEDED = {
    "mathematical": frozenset({"conjecture"}),
    "publication": frozenset({"unknown"}),
    "formalization": frozenset({"unknown", "statement-formalized", "partially-formalized"}),
}
SKIP_DIRS = frozenset({".git", ".venv", "venv", "node_modules", "__pycache__"})


@dataclass(frozen=True)
class Issue:
    code: str
    path: str
    message: str

    def __str__(self) -> str:
        return f"ERROR {self.code} {self.path}: {self.message}"


class StrictLoader(yaml.SafeLoader):
    """SafeLoader with YAML 1.2 booleans, string dates and no duplicate keys."""

    def construct_mapping(self, node, deep=False):  # noqa: D401 - PyYAML hook
        if isinstance(node, yaml.MappingNode):
            seen = set()
            for key_node, _ in node.value:
                key = self.construct_object(key_node, deep=deep)
                if not isinstance(key, str):
                    raise yaml.constructor.ConstructorError(
                        None, None, f"non-string key {key!r}", key_node.start_mark
                    )
                if key in seen:
                    raise yaml.constructor.ConstructorError(
                        None, None, f"duplicate key {key!r}", key_node.start_mark
                    )
                seen.add(key)
        return super().construct_mapping(node, deep=deep)


_DROPPED = {"tag:yaml.org,2002:bool", "tag:yaml.org,2002:timestamp"}
StrictLoader.yaml_implicit_resolvers = {
    first: [(tag, regexp) for tag, regexp in resolvers if tag not in _DROPPED]
    for first, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}
StrictLoader.add_implicit_resolver(
    "tag:yaml.org,2002:bool",
    re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"),
    list("tTfF"),
)


def _pointer(parts) -> str:
    return "/".join(str(p) for p in parts) or "(root)"


def _strings(obj, path=()):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for key, value in obj.items():
            yield from _strings(value, path + (key,))
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            yield from _strings(value, path + (index,))


def _type_of(record_id: str) -> str:
    return record_id.split("/", 1)[0]


def load_validators(schema_dir: Path) -> dict:
    schemas = {}
    resources = []
    for path in sorted(schema_dir.glob("*.schema.json")):
        schema = json.loads(path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        schemas[path.name] = schema
        resources.append((schema["$id"], Resource.from_contents(schema)))
    registry = Registry().with_resources(resources)
    validators = {}
    for record_type in TYPES:
        schema = schemas.get(f"{record_type}.schema.json")
        if schema is None:
            raise FileNotFoundError(f"{schema_dir}/{record_type}.schema.json")
        validators[record_type] = Draft202012Validator(
            schema,
            registry=registry,
            format_checker=Draft202012Validator.FORMAT_CHECKER,
        )
    return validators


def load_records(root: Path, issues: list):
    """Return ({id: (relative path, document)} for readable records, ids of unreadable ones).

    An unreadable record still counts as existing for reference checks, so one broken
    file produces one error instead of an error at every record that mentions it.
    """
    records = {}
    unreadable = set()
    data_dir = root / "data"
    if not data_dir.is_dir():
        issues.append(Issue("E-LAYOUT", "data", "missing data directory"))
        return records, unreadable
    for path in sorted(data_dir.rglob("*")):
        rel_parts = path.relative_to(data_dir).parts
        if any(part.startswith(".") for part in rel_parts) or path.is_dir():
            continue
        rel = path.relative_to(root).as_posix()
        if (
            len(rel_parts) != 2
            or rel_parts[0] not in TYPES
            or path.suffix != ".yaml"
            or not SLUG_RE.match(path.stem)
        ):
            issues.append(
                Issue(
                    "E-LAYOUT",
                    rel,
                    "records must be data/<type>/<slug>.yaml with <type> in "
                    f"{', '.join(TYPES)} and a lowercase slug",
                )
            )
            continue
        expected = f"{rel_parts[0]}/{path.stem}"
        try:
            document = yaml.load(path.read_text(encoding="utf-8"), Loader=StrictLoader)
        except yaml.YAMLError as exc:
            issues.append(Issue("E-YAML", rel, " ".join(str(exc).split())))
            unreadable.add(expected)
            continue
        if not isinstance(document, dict):
            issues.append(Issue("E-YAML", rel, "the top level must be a mapping"))
            unreadable.add(expected)
            continue
        if document.get("id") != expected:
            issues.append(
                Issue("E-ID", rel, f"id must be {expected!r}, found {document.get('id')!r}")
            )
        records[expected] = (rel, document)
    return records, unreadable


def check_schema(records: dict, validators: dict, issues: list) -> set:
    """Report schema errors; return the ids of records that conform."""
    conforming = set()
    for record_id, (rel, document) in records.items():
        validator = validators[_type_of(record_id)]
        errors = sorted(validator.iter_errors(document), key=lambda e: list(map(str, e.absolute_path)))
        for error in errors:
            issues.append(Issue("E-SCHEMA", rel, f"{_pointer(error.absolute_path)}: {error.message}"))
        if not errors:
            conforming.add(record_id)
    return conforming


def check_references(records: dict, unreadable: set, issues: list) -> None:
    for record_id, (rel, document) in records.items():
        for path, value in _strings(document):
            if path == ("id",) or not ID_RE.match(value):
                continue
            if value not in records and value not in unreadable:
                issues.append(Issue("E-REF", rel, f"{_pointer(path)}: unknown record {value!r}"))
            elif value == record_id:
                issues.append(Issue("E-REF", rel, f"{_pointer(path)}: a record may not refer to itself"))


def _assertions(document: dict, axis: str):
    if axis == "publication":
        values = document.get("publication")
    else:
        values = (document.get("status") or {}).get(axis)
    return values if isinstance(values, list) else []


def _policy(issues: list, rel: str, message: str) -> None:
    issues.append(Issue("E-POLICY", rel, message))


def check_assertions(record_id, rel, document, issues) -> None:
    axes = {
        "claim": ("mathematical",),
        "source": ("publication",),
        "formalization": ("formalization",),
    }.get(_type_of(record_id), ())
    for axis in axes:
        current = set()
        for index, assertion in enumerate(_assertions(document, axis)):
            if not isinstance(assertion, dict):
                continue
            value = assertion.get("value")
            where = f"{axis}/{index}"
            as_of, until = assertion.get("as_of"), assertion.get("until")
            if isinstance(as_of, str) and isinstance(until, str) and until < as_of:
                _policy(issues, rel, f"{where}: until {until} is before as_of {as_of}")
            if value not in NO_EVIDENCE_NEEDED[axis] and not assertion.get("evidence"):
                _policy(issues, rel, f"{where}: status {value!r} needs evidence")
            if until is None and isinstance(value, str):
                current.add(value)
        if axis == "mathematical":
            for pair in CONTRADICTORY:
                if pair <= current:
                    first, second = sorted(pair)
                    _policy(
                        issues,
                        rel,
                        f"mathematical: {first!r} and {second!r} cannot both be current; "
                        "close one with until",
                    )


def check_formalization(record_id, rel, document, records, issues) -> None:
    for index, assertion in enumerate(_assertions(document, "formalization")):
        if not isinstance(assertion, dict) or assertion.get("value") not in KERNEL_LEVEL:
            continue
        value = assertion["value"]
        where = f"formalization/{index}"
        audits = [ref for ref in assertion.get("evidence", []) if isinstance(ref, str) and ref.startswith("audit/")]
        if not audits:
            _policy(issues, rel, f"{where}: status {value!r} needs an audit record in evidence")
            continue
        independent = False
        for audit_id in audits:
            if audit_id not in records:
                continue  # reported by check_references
            audit = records[audit_id][1]
            if audit.get("target") != record_id:
                _policy(issues, rel, f"{where}: {audit_id} audits {audit.get('target')!r}, not this record")
            if audit.get("commit") != document.get("commit"):
                _policy(issues, rel, f"{where}: {audit_id} ran at a different commit than the pinned one")
            if audit.get("result") != "pass":
                _policy(issues, rel, f"{where}: {audit_id} has result {audit.get('result')!r}, not 'pass'")
            if audit.get("kind") not in ("axioms", "full"):
                _policy(issues, rel, f"{where}: {audit_id} must be an axioms or full audit for {value!r}")
            axioms = set(audit.get("axioms") or [])
            if "sorryAx" in axioms:
                _policy(issues, rel, f"{where}: {audit_id} reports sorryAx, so {value!r} is not allowed")
            extra = sorted(axioms - STANDARD_AXIOMS - {"sorryAx"})
            if extra and value != "conditional-proof":
                _policy(
                    issues,
                    rel,
                    f"{where}: {audit_id} reports non-standard axioms {extra}; "
                    "record conditional-proof or partially-formalized instead",
                )
            independent = independent or audit.get("independent") is True
        if value == "independently-reproduced" and not independent:
            _policy(issues, rel, f"{where}: independently-reproduced needs an audit with independent: true")


def check_dependency(rel, document, records, issues) -> None:
    kind = document.get("kind")
    source, target = document.get("from"), document.get("to")
    if not isinstance(source, str) or not isinstance(target, str):
        return
    if source == target:
        _policy(issues, rel, "from and to are the same record")
    source_type, target_type = _type_of(source), _type_of(target)
    if kind in LOGICAL_KINDS and (source_type, target_type) != ("claim", "claim"):
        _policy(issues, rel, f"kind {kind!r} connects two claims; use related or analogue otherwise")
    if kind == "revises" and (source_type, target_type) != ("source", "source"):
        _policy(issues, rel, "kind 'revises' connects two sources")
    if kind == "criticizes" and (source_type != "source" or target_type not in ("claim", "source")):
        _policy(issues, rel, "kind 'criticizes' goes from a source to a claim or a source")
    if kind in ("related", "analogue") and not {source_type, target_type} <= {"track", "claim", "source"}:
        _policy(issues, rel, f"kind {kind!r} connects tracks, claims or sources")
    if document.get("basis") == "kernel-checked":
        audits = [ref for ref in document.get("evidence", []) if isinstance(ref, str) and ref.startswith("audit/")]
        passing = [ref for ref in audits if ref in records and records[ref][1].get("result") == "pass"]
        if not passing:
            _policy(issues, rel, "basis 'kernel-checked' needs an audit record with result 'pass' in evidence")


def check_policy(records: dict, conforming: set, issues: list) -> None:
    """Policy rules assume schema-valid input, so they run on conforming records only."""
    for record_id, (rel, document) in records.items():
        if record_id not in conforming:
            continue
        check_assertions(record_id, rel, document, issues)
        record_type = _type_of(record_id)
        if record_type == "formalization":
            check_formalization(record_id, rel, document, records, issues)
        elif record_type == "dependency":
            check_dependency(rel, document, records, issues)


_FENCE_RE = re.compile(r"^(```|~~~).*?^\1", re.MULTILINE | re.DOTALL)
_CODE_RE = re.compile(r"`[^`\n]*`")
_LINK_RE = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")


def check_links(root: Path, issues: list) -> None:
    root_resolved = root.resolve()
    for path in sorted(root.rglob("*.md")):
        rel_parts = path.relative_to(root).parts
        if any(part in SKIP_DIRS for part in rel_parts):
            continue
        rel = path.relative_to(root).as_posix()
        text = _CODE_RE.sub("", _FENCE_RE.sub("", path.read_text(encoding="utf-8")))
        for target in _LINK_RE.findall(text):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE) or target.startswith("#"):
                continue
            local = unquote(target.split("#", 1)[0])
            if not local:
                continue
            resolved = (path.parent / local).resolve()
            if root_resolved not in resolved.parents and resolved != root_resolved:
                issues.append(Issue("E-LINK", rel, f"{target!r} points outside the repository"))
            elif not resolved.exists():
                issues.append(Issue("E-LINK", rel, f"{target!r} does not exist"))


def validate(root: Path, schema_dir: Path | None = None, links: bool = True):
    """Validate a repository tree. Returns (issues, record counts by type)."""
    issues: list = []
    validators = load_validators(schema_dir or root / "schemas")
    records, unreadable = load_records(root, issues)
    conforming = check_schema(records, validators, issues)
    check_references(records, unreadable, issues)
    check_policy(records, conforming, issues)
    if links:
        check_links(root, issues)
    counts = {record_type: 0 for record_type in TYPES}
    for record_id in records:
        counts[_type_of(record_id)] += 1
    return issues, counts


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--no-links", action="store_true", help="skip the Markdown link check")
    args = parser.parse_args(argv)
    issues, counts = validate(args.root, links=not args.no_links)
    for issue in issues:
        print(issue)
    summary = ", ".join(f"{count} {record_type}" for record_type, count in counts.items())
    if issues:
        print(f"FAILED: {len(issues)} error(s); records: {summary}")
        return 1
    print(f"OK: records: {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
