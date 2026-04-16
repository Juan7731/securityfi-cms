"""
Internal linking audit for SecurityFi site.
Reads all .md files in src/content/sivut/, collects slugs,
and validates sisaisetLinkit arrays against the full slug registry.
"""
import yaml
import glob
import os
import sys
import re
from collections import defaultdict

BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        'src', 'content', 'sivut')


def parse_frontmatter(filepath):
    """Parse YAML front matter from a markdown file."""
    with open(filepath, encoding='utf-8') as f:
        text = f.read()
    if not text.startswith('---'):
        return None, text
    parts = text.split('---', 2)
    if len(parts) < 3:
        return None, text
    try:
        fm = yaml.safe_load(parts[1])
    except yaml.YAMLError as e:
        print(f"  YAML ERROR in {filepath}: {e}")
        return None, text
    return fm, text


def get_all_pages():
    """Load all pages with their front matter."""
    pages = {}
    files = glob.glob(os.path.join(BASE_DIR, '**', '*.md'), recursive=True)
    for filepath in sorted(files):
        fm, raw_text = parse_frontmatter(filepath)
        if fm is None:
            continue
        slug = fm.get('slug', '')
        if not slug:
            continue
        pages[slug] = {
            'filepath': filepath,
            'fm': fm,
            'raw_text': raw_text,
            'silo': fm.get('silo', 0),
            'miniSilo': fm.get('miniSilo', ''),
            'sisaisetLinkit': fm.get('sisaisetLinkit', []) or [],
        }
    return pages


def determine_anchor_slug(slug, mini_silo, silo):
    """Determine the anchor page slug for a given page."""
    # The anchor page is the minisilo root: kameravalvonta/<miniSilo>
    # For silo 1, if miniSilo matches a known pattern, the anchor is kameravalvonta/<miniSilo>
    if not mini_silo:
        return None
    # Silo root pages (kameravalvonta, kameravalvonta/teknologia, etc.) are their own anchors
    parts = slug.replace('kameravalvonta/', '').split('/')
    if len(parts) <= 1:
        # This IS the anchor page (or a standalone page)
        return None
    # The anchor is kameravalvonta/<miniSilo>
    return f'kameravalvonta/{mini_silo}'


def get_silo_slugs(pages, silo_num):
    """Get all slugs in a given silo."""
    return [s for s, p in pages.items() if p['silo'] == silo_num]


def get_minisilo_slugs(pages, mini_silo, silo_num):
    """Get all slugs in a given minisilo."""
    return [s for s, p in pages.items()
            if p['miniSilo'] == mini_silo and p['silo'] == silo_num]


def run_audit(pages):
    """Run the full internal linking audit."""
    all_slugs = set(pages.keys())
    # Build incoming links map
    incoming = defaultdict(set)
    for slug, page in pages.items():
        for link in page['sisaisetLinkit']:
            incoming[link].add(slug)

    # Results containers
    broken_links = []          # (source_slug, target_slug)
    orphan_pages = []          # slugs with no incoming links
    cross_silo_links = []      # (source_slug, source_silo, target_slug, target_silo)
    missing_anchor_links = []  # sub-pages not linking to their anchor
    anchor_missing_subs = []   # anchor pages not linking to their sub-pages
    empty_link_pages = []      # pages with empty sisaisetLinkit
    duplicate_slugs = []       # files with same slug

    # Check for duplicate slugs
    slug_files = defaultdict(list)
    files = glob.glob(os.path.join(BASE_DIR, '**', '*.md'), recursive=True)
    for filepath in sorted(files):
        fm, _ = parse_frontmatter(filepath)
        if fm:
            s = fm.get('slug', '')
            if s:
                slug_files[s].append(filepath)
    for s, flist in slug_files.items():
        if len(flist) > 1:
            duplicate_slugs.append((s, flist))

    # 1. Check broken links
    for slug, page in pages.items():
        for link in page['sisaisetLinkit']:
            if link not in all_slugs:
                broken_links.append((slug, link))

    # 2. Check orphan pages (no incoming links from any page)
    for slug in all_slugs:
        if slug not in incoming or len(incoming[slug]) == 0:
            orphan_pages.append(slug)

    # 3. Check cross-silo links
    for slug, page in pages.items():
        for link in page['sisaisetLinkit']:
            if link in pages:
                target_silo = pages[link]['silo']
                if target_silo != page['silo']:
                    cross_silo_links.append((slug, page['silo'], link, target_silo))

    # 4. Check anchor <-> sub-page linking
    # Group by minisilo
    minisilod = defaultdict(list)
    for slug, page in pages.items():
        ms = page['miniSilo']
        silo = page['silo']
        if ms:
            minisilod[(silo, ms)].append(slug)

    for (silo, ms), slugs in minisilod.items():
        anchor = f'kameravalvonta/{ms}'
        if anchor not in all_slugs:
            continue
        sub_pages = [s for s in slugs if s != anchor]
        if not sub_pages:
            continue

        # Check sub-pages link back to anchor
        for sub in sub_pages:
            links = pages[sub]['sisaisetLinkit']
            if anchor not in links:
                missing_anchor_links.append((sub, anchor))

        # Check anchor links to sub-pages
        anchor_links = pages[anchor]['sisaisetLinkit']
        for sub in sub_pages:
            if sub not in anchor_links:
                anchor_missing_subs.append((anchor, sub))

    # 5. Empty link pages
    for slug, page in pages.items():
        if not page['sisaisetLinkit']:
            empty_link_pages.append(slug)

    return {
        'broken_links': broken_links,
        'orphan_pages': sorted(orphan_pages),
        'cross_silo_links': cross_silo_links,
        'missing_anchor_links': missing_anchor_links,
        'anchor_missing_subs': anchor_missing_subs,
        'empty_link_pages': sorted(empty_link_pages),
        'duplicate_slugs': duplicate_slugs,
    }


def print_report(results, pages):
    """Print the audit report."""
    print("=" * 70)
    print("INTERNAL LINKING AUDIT REPORT")
    print("=" * 70)
    print(f"\nTotal pages: {len(pages)}")
    print(f"Total unique slugs: {len(set(pages.keys()))}")

    # Duplicate slugs
    print(f"\n{'='*70}")
    print(f"DUPLICATE SLUGS: {len(results['duplicate_slugs'])}")
    print(f"{'='*70}")
    for slug, flist in results['duplicate_slugs']:
        print(f"  Slug: {slug}")
        for fp in flist:
            print(f"    -> {os.path.relpath(fp, BASE_DIR)}")

    # Broken links
    print(f"\n{'='*70}")
    print(f"BROKEN LINKS (target slug not found): {len(results['broken_links'])}")
    print(f"{'='*70}")
    for src, tgt in results['broken_links']:
        print(f"  {src} -> {tgt}")

    # Orphan pages
    print(f"\n{'='*70}")
    print(f"ORPHAN PAGES (no incoming links): {len(results['orphan_pages'])}")
    print(f"{'='*70}")
    for slug in results['orphan_pages']:
        p = pages[slug]
        print(f"  {slug} (silo {p['silo']}, miniSilo={p['miniSilo']})")

    # Cross-silo links
    print(f"\n{'='*70}")
    print(f"CROSS-SILO LINKS: {len(results['cross_silo_links'])}")
    print(f"{'='*70}")
    for src, src_silo, tgt, tgt_silo in results['cross_silo_links']:
        print(f"  {src} (silo {src_silo}) -> {tgt} (silo {tgt_silo})")

    # Sub-pages not linking to anchor
    print(f"\n{'='*70}")
    print(f"SUB-PAGES NOT LINKING TO ANCHOR: {len(results['missing_anchor_links'])}")
    print(f"{'='*70}")
    for sub, anchor in results['missing_anchor_links']:
        print(f"  {sub} -> missing link to {anchor}")

    # Anchor pages not linking to sub-pages
    print(f"\n{'='*70}")
    print(f"ANCHOR PAGES MISSING LINKS TO SUB-PAGES: {len(results['anchor_missing_subs'])}")
    print(f"{'='*70}")
    for anchor, sub in results['anchor_missing_subs']:
        print(f"  {anchor} -> missing link to {sub}")

    # Empty link pages
    print(f"\n{'='*70}")
    print(f"PAGES WITH EMPTY sisaisetLinkit: {len(results['empty_link_pages'])}")
    print(f"{'='*70}")
    for slug in results['empty_link_pages']:
        p = pages[slug]
        print(f"  {slug} (silo {p['silo']}, miniSilo={p['miniSilo']})")

    print(f"\n{'='*70}")
    print("SUMMARY")
    print(f"{'='*70}")
    print(f"  Duplicate slugs:              {len(results['duplicate_slugs'])}")
    print(f"  Broken links:                 {len(results['broken_links'])}")
    print(f"  Orphan pages:                 {len(results['orphan_pages'])}")
    print(f"  Cross-silo links:             {len(results['cross_silo_links'])}")
    print(f"  Sub->anchor missing:          {len(results['missing_anchor_links'])}")
    print(f"  Anchor->sub missing:          {len(results['anchor_missing_subs'])}")
    print(f"  Empty sisaisetLinkit:          {len(results['empty_link_pages'])}")


if __name__ == '__main__':
    print("Loading pages...")
    pages = get_all_pages()
    print(f"Loaded {len(pages)} pages.\n")

    print("Running audit...")
    results = run_audit(pages)

    print_report(results, pages)
