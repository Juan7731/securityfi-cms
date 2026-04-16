#!/usr/bin/env python3
"""
Internal linking audit for securityfi-site.
Reads all .md files in src/content/sivut/, collects slugs from YAML front matter,
and checks internal linking consistency.
"""

import os
import re
import yaml
import json
from pathlib import Path
from collections import defaultdict

BASE_DIR = Path(r"D:/000_securityfi-site/src/content/sivut")

def parse_frontmatter(filepath):
    """Parse YAML front matter from a markdown file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    match = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if not match:
        return None, content

    try:
        fm = yaml.safe_load(match.group(1))
        return fm, content
    except yaml.YAMLError as e:
        print(f"  YAML ERROR in {filepath}: {e}")
        return None, content


def get_all_pages():
    """Collect all pages with their front matter."""
    pages = {}
    for md_file in BASE_DIR.rglob("*.md"):
        fm, content = parse_frontmatter(md_file)
        if fm and 'slug' in fm:
            pages[fm['slug']] = {
                'file': str(md_file),
                'frontmatter': fm,
                'content': content,
                'slug': fm['slug'],
                'silo': fm.get('silo'),
                'miniSilo': fm.get('miniSilo'),
                'sisaisetLinkit': fm.get('sisaisetLinkit', []) or [],
                'title': fm.get('title', ''),
                'h1': fm.get('h1', ''),
            }
    return pages


def determine_anchor(slug, pages):
    """Determine the anchor page for a given slug based on miniSilo."""
    page = pages[slug]
    mini = page.get('miniSilo')
    silo = page.get('silo')

    # If page has no miniSilo, it might be the anchor itself or a top-level page
    if not mini:
        return None

    # The anchor page is the one whose slug ends with the miniSilo name
    # and doesn't have further sub-path segments after the miniSilo
    # e.g., for miniSilo "apteekkeihin", anchor is "kameravalvonta/apteekkeihin"
    for s, p in pages.items():
        if s == slug:
            continue
        if p.get('miniSilo') == mini and p.get('silo') == silo:
            # Check if this is the anchor (shorter slug, no sub-path after miniSilo)
            parts = s.split('/')
            slug_parts = slug.split('/')
            if len(parts) < len(slug_parts):
                # This could be the anchor
                if s.endswith('/' + mini) or s == mini:
                    return s

    # Fallback: find the shortest slug with same miniSilo and silo
    candidates = [(s, p) for s, p in pages.items()
                  if p.get('miniSilo') == mini and p.get('silo') == silo and s != slug]
    if candidates:
        candidates.sort(key=lambda x: len(x[0]))
        return candidates[0][0]

    return None


def audit():
    pages = get_all_pages()
    all_slugs = set(pages.keys())

    print(f"{'='*80}")
    print(f"INTERNAL LINKING AUDIT - securityfi-site")
    print(f"{'='*80}")
    print(f"\nTotal pages found: {len(all_slugs)}")

    # 1. Collect all slugs per silo
    silos = defaultdict(list)
    for slug, page in pages.items():
        silos[page['silo']].append(slug)

    print(f"\nPages per silo:")
    for silo_num in sorted(silos.keys()):
        print(f"  Silo {silo_num}: {len(silos[silo_num])} pages")

    # 2. Collect miniSilos
    mini_silos = defaultdict(list)
    for slug, page in pages.items():
        ms = page.get('miniSilo')
        if ms:
            key = (page['silo'], ms)
            mini_silos[key].append(slug)

    print(f"\nMiniSilos found: {len(mini_silos)}")
    for (silo, ms), slugs in sorted(mini_silos.items()):
        print(f"  Silo {silo} / {ms}: {len(slugs)} pages")

    # 3. Check for broken links
    print(f"\n{'='*80}")
    print("BROKEN LINKS (target slug doesn't exist)")
    print(f"{'='*80}")
    broken_links = []
    for slug, page in sorted(pages.items()):
        for link in page['sisaisetLinkit']:
            if link not in all_slugs:
                broken_links.append((slug, link))
                print(f"  {slug}")
                print(f"    -> BROKEN: {link}")

    if not broken_links:
        print("  None found!")
    print(f"\n  Total broken links: {len(broken_links)}")

    # 4. Build incoming links map
    incoming = defaultdict(set)
    for slug, page in pages.items():
        for link in page['sisaisetLinkit']:
            if link in all_slugs:
                incoming[link].add(slug)

    # 5. Orphan pages (no incoming links)
    print(f"\n{'='*80}")
    print("ORPHAN PAGES (no incoming links from any other page)")
    print(f"{'='*80}")
    orphans = []
    for slug in sorted(all_slugs):
        if slug not in incoming:
            orphans.append(slug)
            page = pages[slug]
            print(f"  [{page['silo']}] {slug}")
            print(f"       miniSilo: {page.get('miniSilo', 'none')}")

    print(f"\n  Total orphan pages: {len(orphans)}")

    # 6. Pages with empty sisaisetLinkit
    print(f"\n{'='*80}")
    print("PAGES WITH EMPTY sisaisetLinkit")
    print(f"{'='*80}")
    empty_links = []
    for slug in sorted(all_slugs):
        page = pages[slug]
        if not page['sisaisetLinkit']:
            empty_links.append(slug)
            print(f"  [{page['silo']}] {slug}")
            print(f"       miniSilo: {page.get('miniSilo', 'none')}")

    print(f"\n  Total pages with empty sisaisetLinkit: {len(empty_links)}")

    # 7. Check anchor page back-links
    print(f"\n{'='*80}")
    print("MINISILO PAGES NOT LINKING BACK TO ANCHOR")
    print(f"{'='*80}")
    missing_anchor_links = []
    for (silo, ms), ms_slugs in sorted(mini_silos.items()):
        # Find anchor page (shortest slug)
        ms_slugs_sorted = sorted(ms_slugs, key=len)
        anchor = ms_slugs_sorted[0]

        for slug in ms_slugs:
            if slug == anchor:
                continue
            page = pages[slug]
            if anchor not in page['sisaisetLinkit']:
                missing_anchor_links.append((slug, anchor))
                print(f"  {slug}")
                print(f"    -> should link to anchor: {anchor}")

    if not missing_anchor_links:
        print("  All minisilo pages link to their anchor!")
    print(f"\n  Total missing anchor back-links: {len(missing_anchor_links)}")

    # 8. Summary
    print(f"\n{'='*80}")
    print("SUMMARY")
    print(f"{'='*80}")
    print(f"  Total pages: {len(all_slugs)}")
    print(f"  Broken links: {len(broken_links)}")
    print(f"  Orphan pages: {len(orphans)}")
    print(f"  Empty sisaisetLinkit: {len(empty_links)}")
    print(f"  Missing anchor back-links: {len(missing_anchor_links)}")

    # Return data for fixing
    return {
        'pages': pages,
        'all_slugs': all_slugs,
        'broken_links': broken_links,
        'orphans': orphans,
        'empty_links': empty_links,
        'missing_anchor_links': missing_anchor_links,
        'mini_silos': mini_silos,
        'incoming': incoming,
    }


if __name__ == '__main__':
    audit()
