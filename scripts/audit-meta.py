#!/usr/bin/env python3
"""
Meta-level audit for SecurityFi site.
Checks all .md files in src/content/sivut/ recursively for:
1. H1 vs metaTitle differentiation (flags identical)
2. metaDescription uniqueness (flags duplicates)
3. metaDescription length (flags <80 or >160 chars)
4. metaTitle length (flags <20 or >65 chars)
5. aiVastaus uniqueness (flags duplicates)
"""

import os
import re
import sys
import yaml
from pathlib import Path
from collections import defaultdict

CONTENT_DIR = Path(__file__).resolve().parent.parent / "src" / "content" / "sivut"


def extract_frontmatter(filepath):
    """Extract YAML frontmatter from a markdown file."""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    match = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return None
    try:
        return yaml.safe_load(match.group(1))
    except yaml.YAMLError as e:
        print(f"  YAML parse error in {filepath}: {e}")
        return None


def main():
    md_files = sorted(CONTENT_DIR.rglob("*.md"))
    print(f"Scanning {len(md_files)} .md files in {CONTENT_DIR}\n")

    pages = []
    for f in md_files:
        fm = extract_frontmatter(f)
        if fm:
            pages.append({"file": f, "fm": fm})
        else:
            print(f"  WARNING: No frontmatter in {f.relative_to(CONTENT_DIR)}")

    issues_total = 0

    # 1. H1 vs metaTitle
    print("=" * 70)
    print("1. H1 === metaTitle (should differ)")
    print("=" * 70)
    h1_eq_meta = []
    for p in pages:
        h1 = (p["fm"].get("h1") or "").strip()
        mt = (p["fm"].get("metaTitle") or "").strip()
        if h1 and mt and h1 == mt:
            h1_eq_meta.append(p)
    if h1_eq_meta:
        for p in h1_eq_meta:
            rel = p["file"].relative_to(CONTENT_DIR)
            print(f"  ISSUE: {rel}")
            print(f"    H1 = metaTitle = \"{p['fm']['h1']}\"")
        issues_total += len(h1_eq_meta)
    else:
        print("  OK: No pages with identical H1 and metaTitle.")
    print()

    # 2. metaDescription uniqueness
    print("=" * 70)
    print("2. Duplicate metaDescription values")
    print("=" * 70)
    desc_map = defaultdict(list)
    for p in pages:
        desc = (p["fm"].get("metaDescription") or "").strip()
        if desc:
            desc_map[desc].append(p)
    dup_descs = {k: v for k, v in desc_map.items() if len(v) > 1}
    if dup_descs:
        for desc, ps in dup_descs.items():
            print(f"  DUPLICATE metaDescription ({len(ps)} pages):")
            print(f"    \"{desc[:100]}...\"" if len(desc) > 100 else f"    \"{desc}\"")
            for p in ps:
                print(f"      - {p['file'].relative_to(CONTENT_DIR)}")
        issues_total += sum(len(v) for v in dup_descs.values())
    else:
        print("  OK: All metaDescription values are unique.")
    print()

    # 3. metaDescription length
    print("=" * 70)
    print("3. metaDescription length issues (<80 or >160 chars)")
    print("=" * 70)
    desc_issues = []
    for p in pages:
        desc = (p["fm"].get("metaDescription") or "").strip()
        if not desc:
            desc_issues.append((p, 0, "MISSING"))
        elif len(desc) < 80:
            desc_issues.append((p, len(desc), "TOO SHORT"))
        elif len(desc) > 160:
            desc_issues.append((p, len(desc), "TOO LONG"))
    if desc_issues:
        for p, length, problem in desc_issues:
            rel = p["file"].relative_to(CONTENT_DIR)
            desc = (p["fm"].get("metaDescription") or "").strip()
            print(f"  {problem} ({length} chars): {rel}")
            print(f"    \"{desc}\"")
        issues_total += len(desc_issues)
    else:
        print("  OK: All metaDescription values are 80-160 chars.")
    print()

    # 4. metaTitle length
    print("=" * 70)
    print("4. metaTitle length issues (<20 or >65 chars)")
    print("=" * 70)
    title_issues = []
    for p in pages:
        mt = (p["fm"].get("metaTitle") or "").strip()
        if not mt:
            title_issues.append((p, 0, "MISSING"))
        elif len(mt) < 20:
            title_issues.append((p, len(mt), "TOO SHORT"))
        elif len(mt) > 65:
            title_issues.append((p, len(mt), "TOO LONG"))
    if title_issues:
        for p, length, problem in title_issues:
            rel = p["file"].relative_to(CONTENT_DIR)
            mt = (p["fm"].get("metaTitle") or "").strip()
            print(f"  {problem} ({length} chars): {rel}")
            print(f"    \"{mt}\"")
        issues_total += len(title_issues)
    else:
        print("  OK: All metaTitle values are 20-65 chars.")
    print()

    # 5. aiVastaus uniqueness
    print("=" * 70)
    print("5. Duplicate aiVastaus values")
    print("=" * 70)
    ai_map = defaultdict(list)
    for p in pages:
        ai = (p["fm"].get("aiVastaus") or "").strip()
        if ai:
            ai_map[ai].append(p)
    dup_ai = {k: v for k, v in ai_map.items() if len(v) > 1}
    if dup_ai:
        for ai_text, ps in dup_ai.items():
            print(f"  DUPLICATE aiVastaus ({len(ps)} pages):")
            print(f"    \"{ai_text[:100]}...\"" if len(ai_text) > 100 else f"    \"{ai_text}\"")
            for p in ps:
                print(f"      - {p['file'].relative_to(CONTENT_DIR)}")
        issues_total += sum(len(v) for v in dup_ai.values())
    else:
        print("  OK: All aiVastaus values are unique.")
    print()

    # Summary
    print("=" * 70)
    print(f"TOTAL ISSUES: {issues_total}")
    print("=" * 70)


if __name__ == "__main__":
    main()
