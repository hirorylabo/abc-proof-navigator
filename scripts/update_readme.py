#!/usr/bin/env python3
"""Refresh the bilingual data blocks and the GitHub landing page from README.md."""

import re
from collections import Counter

from import_iut_registry import ROOT, SOURCE
from validate import TYPES, load_records


def read_data():
    issues = []
    records, _ = load_records(ROOT, issues)
    if issues:
        raise ValueError(str(issues[0]))
    return {rid: doc for rid, (_, doc) in records.items()}


def current(record, axis):
    """Count a record once per active value, even if several versions support it."""
    assertions = record["publication"] if axis == "publication" else record["status"][axis]
    return {a["value"] for a in assertions if "until" not in a}


def counts(rows, axis):
    return Counter(value for row in rows for value in current(row, axis))


def labels(totals):
    if len(totals) == 1:
        return next(iter(totals))
    return " · ".join(f"{value} {count}" for value, count in sorted(totals.items()))


def graph(lines):
    return "\n".join(["```mermaid", "flowchart TB", *lines, "```"])


def dependencies(records, edges, claims, ja):
    refs = [(r["id"], r["abc_formulation"]) for r in claims if "abc_formulation" in r]
    endpoints = {e[k] for e in edges for k in ("from", "to")}
    nodes = sorted(endpoints.union(*refs))
    ids = {rid: f"C{i}" for i, rid in enumerate(nodes)}
    lines = []
    for rid in nodes:
        state = ", ".join(sorted(current(records[rid], "mathematical")))
        lines.append(f'  {ids[rid]}["{rid} · {state}"]')
    for e in edges:
        label = e["kind"]
        if "basis" in e:
            label += " · basis " + e["basis"]
        lines.append(f'  {ids[e["from"]]} -->|"{label}"| {ids[e["to"]]}')
    ref = "参照" if ja else "reference"
    for src, dst in refs:
        lines.append(f'  {ids[src]} -.->|"abc_formulation · {ref}"| {ids[dst]}')
    return graph(lines)


def blocks(records, ja):
    rows = {t: [r for rid, r in records.items() if rid.startswith(t + "/")] for t in TYPES}
    claims = rows["claim"]
    tasks = [r for r in rows["task"] if r["state"] == "open"]
    forms = rows["formalization"]
    sources = rows["source"]
    pin = records[SOURCE]["locator"]["commit"]
    explorer = [f for f in forms if f["repo"] == SOURCE and f["commit"] == pin]
    registry = sum(r.get("registry", {}).get("commit") == pin for r in sources)
    retrieval = Counter(r["retrieval"]["status"] for r in sources)

    names = {"dependency": "Dep", "formalization": "Form"}
    unit = " 件" if ja else ""
    states = {
        "formalization": counts(forms, "formalization"),
        "task": Counter(r["state"] for r in rows["task"]),
        "attempt": Counter(r["outcome"] for r in rows["attempt"]),
    }
    nodes = []
    for t in TYPES:
        key = names.get(t, t.title())
        extra = " · " + labels(states[t]) if t in states else ""
        nodes.append(f'    {key}["{t} · {len(rows[t])}{unit}{extra}"]')

    track_rows = []
    for t in sorted(rows["track"], key=lambda r: r["code"]):
        name = t["name"]["ja" if ja else "en"]
        if t["kind"] == "cross-cutting":
            name += "（横断）" if ja else " (cross-cutting)"
        nc, nt = (sum(t["id"] in r.get("tracks", []) for r in group) for group in (claims, tasks))
        track_rows.append(f'| {t["code"]} · {name} | `{t["data_status"]}` | {nc} | {nt} |')

    status_rows = []
    for axis, totals in [
        ("mathematical", counts(claims, "mathematical")),
        ("publication", counts(sources, "publication")),
        ("retrieval", retrieval),
        ("formalization", states["formalization"]),
    ]:
        for status, count in sorted(totals.items()):
            status_rows.append(f"| `{axis}` | `{status}` | {count} |")

    if ja:
        summary = (f'命題 {len(claims)} 件、出典 {len(sources)} 件、依存関係 {len(rows["dependency"])} 件、'
                   f'形式化 {len(forms)} 件、未解決の課題 {len(tasks)} 件、試行 {len(rows["attempt"])} 件。'
                   f'Navigator 独自の監査記録は **{len(rows["audit"])} 件**です。')
        registry_label = f"固定版の {registry} 行"
    else:
        summary = (f'{len(claims)} claims, {len(sources)} sources, {len(rows["dependency"])} dependencies, '
                   f'{len(forms)} formalization records, {len(tasks)} open tasks and {len(rows["attempt"])} attempts. '
                   f'Navigator has **{len(rows["audit"])} audit records**.')
        registry_label = f"{registry} rows at the pin"

    return {
        "records": "\n".join(nodes),
        "explorer": f'  Explorer["{records[SOURCE]["locator"]["repo"]} · {pin[:7]}"]',
        "retrieved": f'  Src["{SOURCE} · retrieval {records[SOURCE]["retrieval"]["status"]}"]',
        "registry": f'  Reg["prior-art/registry.tsv · {registry_label}"]',
        "forms": f'  Forms["formalization · {len(explorer)}{unit} · {labels(counts(explorer, "formalization"))}"]',
        "tracks": "\n".join(track_rows),
        "status": "\n".join(status_rows),
        "dependencies": dependencies(records, rows["dependency"], claims, ja),
        "summary": summary,
    }


def render(text, records):
    """Refresh marked prose and tables, and the variable nodes inside the first two figures."""
    en, ja = text.split("\n## 日本語\n")
    sections = []
    for japanese, part in [(False, en), (True, ja)]:
        for key, content in blocks(records, japanese).items():
            if key == "records":
                pattern = r"^    Track\[.*?^    Attempt\[.*?\]$"
            elif key in ("explorer", "retrieved", "registry", "forms"):
                node = content.split("[", 1)[0]
                pattern = rf"^{node}\[[^\n]*\]$"
            elif key in ("tracks", "status"):
                tag = r"A · " if key == "tracks" else "`mathematical`"
                pattern = rf"^\| {tag}[^\n]*(?:\n\| [^\n]*)*"
            else:
                pattern = f"<!-- data:{key} -->.*?<!-- /data:{key} -->"
                content = f"<!-- data:{key} -->\n\n{content}\n\n<!-- /data:{key} -->"
            part, n = re.subn(pattern, lambda _: content, part, flags=re.M | re.S)
            if n != 1:
                raise ValueError(f"Expected one {key} block per language, found {n}")
        sections.append(part)
    return "\n## 日本語\n".join(sections)


def github_readme(text):
    # Links from .github/ need one more level. Leave anchors and URLs alone.
    return "<!-- Generated by scripts/update_readme.py from README.md -->\n" + re.sub(
        r"\]\((?!#|[a-zA-Z][\w+.-]*:)", "](../", text
    )


if __name__ == "__main__":
    path = ROOT / "README.md"
    result = render(path.read_text(encoding="utf-8"), read_data())
    path.write_text(result, encoding="utf-8")
    (ROOT / ".github/README.md").write_text(github_readme(result), encoding="utf-8")
