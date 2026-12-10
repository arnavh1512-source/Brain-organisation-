#!/usr/bin/env python3
"""Structural checker for the Northwind Media Brain (FICTIONAL demo data).

No AI, no installs. Checks:
  1. Every key fact has a "(Source: ...)" note.
  2. Every source file named on a page exists in /sources.
  3. Every link to another Brain page works.
  4. Every page is linked from at least one other page (no orphans).
  5. "Last checked" is present and not older than --stale-days (default 90).
  6. Every decision page has a "Date:" fact.
  7. Every page has the required sections.

Usage:
  python3 scripts/check_brain.py                  # uses today's date
  python3 scripts/check_brain.py --today 2026-12-10

Writes logs/structural-<date>.md and prints a summary.
Exit code: 0 = no problems, 1 = problems found.
"""
import argparse
import datetime as dt
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRAIN = ROOT / "brain"
LOGS = ROOT / "logs"
REQUIRED = ["## Summary", "## Key facts", "## Links", "## Source", "Last checked:", "Confidence:"]
LINK_RE = re.compile(r"\]\(([^)#]+\.md)\)")
SOURCE_RE = re.compile(r"sources/[\w.\-]+")


def section(text, start, end):
    """Return the text between two headings (or '' if missing)."""
    if start not in text:
        return ""
    part = text.split(start, 1)[1]
    return part.split(end, 1)[0] if end in part else part


def check(today, stale_days, root=ROOT):
    pages = sorted(p for p in (root / "brain").rglob("*.md") if not p.name.startswith("_"))
    problems = []  # (severity, check, page, detail, fix)
    inbound = {p.resolve(): 0 for p in pages}

    def add(sev, kind, page, detail, fix):
        problems.append((sev, kind, page.relative_to(root).as_posix(), detail, fix))

    for page in pages:
        text = page.read_text(encoding="utf-8")

        for req in REQUIRED:
            if req not in text:
                add("medium", "missing section", page, f"No '{req}'", f"Add '{req}' from brain/_template.md")

        for line in section(text, "## Key facts", "## Links").splitlines():
            if line.strip().startswith("- ") and "(Source:" not in line:
                add("high", "missing source", page, f"Fact has no source: `{line.strip()[2:]}`",
                    "Add (Source: sources/<file>) or remove the fact")

        for src in sorted(set(SOURCE_RE.findall(text))):
            if not (root / src).exists():
                add("high", "source not found", page, f"`{src}` does not exist", "Fix the file name or add the source")

        for target in LINK_RE.findall(text):
            dest = (page.parent / target).resolve()
            if dest not in inbound:
                add("medium", "broken link", page, f"Link to `{target}` goes nowhere", "Fix or remove the link")
            elif dest != page.resolve():
                inbound[dest] += 1

        m = re.search(r"^Last checked:\s*(\S+)", text, re.M)
        if m:
            try:
                age = (today - dt.date.fromisoformat(m.group(1))).days
                if age > stale_days:
                    add("medium", "stale", page, f"Last checked {m.group(1)} ({age} days ago, limit {stale_days})",
                        "Re-check the page against its sources and update the date")
            except ValueError:
                add("medium", "bad date", page, f"'Last checked' is not a date: {m.group(1)}", "Use YYYY-MM-DD")

        if page.parent.name == "decisions" and not re.search(r"^- Date:\s*\d{4}-\d{2}-\d{2}", text, re.M):
            add("high", "decision has no date", page, "No '- Date: YYYY-MM-DD' fact",
                "Add the date from the source, or mark the decision as not final")

    for page in pages:
        if inbound[page.resolve()] == 0:
            add("medium", "orphan page", page, "No other Brain page links here", "Link to it from a related page")

    return pages, problems


def write_log(today, stale_days, pages, problems):
    LOGS.mkdir(exist_ok=True)
    out = LOGS / f"structural-{today.isoformat()}.md"
    lines = [
        f"# Structural check: {today.isoformat()}",
        "",
        "> FICTIONAL DEMO DATA. Made by `scripts/check_brain.py` (no AI).",
        "",
        f"Pages checked: {len(pages)}. Stale limit: {stale_days} days. Problems found: {len(problems)}.",
        "",
        "| # | Severity | Check | Page | Problem | Proposed fix |",
        "|---|---|---|---|---|---|",
    ]
    for i, (sev, kind, page, detail, fix) in enumerate(problems, 1):
        lines.append(f"| {i} | {sev} | {kind} | `{page}` | {detail} | {fix} |")
    if not problems:
        lines.append("| - | - | - | - | No problems found | - |")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today(), help="YYYY-MM-DD")
    ap.add_argument("--stale-days", type=int, default=90)
    args = ap.parse_args()
    pages, problems = check(args.today, args.stale_days)
    out = write_log(args.today, args.stale_days, pages, problems)
    print(f"Checked {len(pages)} pages. Problems: {len(problems)}.")
    for sev, kind, page, detail, _ in problems:
        print(f"  [{sev}] {kind}: {page}: {detail}")
    print(f"Log written to {out.relative_to(ROOT)}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
