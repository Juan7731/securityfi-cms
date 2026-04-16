"""Fix orphan pages and pages with empty sisaisetLinkit."""
import yaml, glob, os
from collections import defaultdict

base = 'D:/000_securityfi-site/src/content/sivut'
files = glob.glob(os.path.join(base, '**/*.md'), recursive=True)

pages = {}
for f in sorted(files):
    with open(f, 'r', encoding='utf-8') as fh:
        content = fh.read()
    parts = content.split('---', 2)
    if len(parts) < 3: continue
    try: fm = yaml.safe_load(parts[1])
    except: continue
    slug = fm.get('slug', '')
    pages[slug] = {
        'file': f,
        'fm': fm,
        'body': parts[2],
        'links': fm.get('sisaisetLinkit', []) or [],
        'silo': fm.get('silo', 0),
        'miniSilo': fm.get('miniSilo', ''),
    }

all_slugs = set(pages.keys())

# Build minisilo groupings
minisilo_groups = defaultdict(list)
for slug, data in pages.items():
    mini = data['miniSilo']
    silo = data['silo']
    if mini:
        minisilo_groups[(silo, mini)].append(slug)

# Build silo groupings
silo_groups = defaultdict(list)
for slug, data in pages.items():
    silo_groups[data['silo']].append(slug)

# Find anchor pages for each minisilo
def find_anchor(silo, mini):
    candidates = [s for s in minisilo_groups.get((silo, mini), [])
                  if s.count('/') == 1 or (s.count('/') == 2 and not s.split('/')[-1])]
    if not candidates:
        # Try finding the shortest slug in the group
        group = minisilo_groups.get((silo, mini), [])
        if group:
            candidates = [min(group, key=len)]
    return candidates[0] if candidates else None

def get_sibling_slugs(slug, data):
    """Get related slugs from the same minisilo."""
    silo = data['silo']
    mini = data['miniSilo']
    if not mini:
        return [s for s in silo_groups.get(silo, []) if s != slug][:4]
    group = minisilo_groups.get((silo, mini), [])
    return [s for s in group if s != slug]

updated = 0

for slug, data in sorted(pages.items()):
    links = data['links']
    changed = False

    if not links:
        # Generate links based on context
        new_links = []
        silo = data['silo']
        mini = data['miniSilo']

        # 1. Link to anchor page
        anchor = find_anchor(silo, mini)
        if anchor and anchor != slug:
            new_links.append(anchor)

        # 2. Link to 2-3 siblings
        siblings = get_sibling_slugs(slug, data)
        for sib in siblings:
            if sib != slug and sib not in new_links and len(new_links) < 4:
                new_links.append(sib)

        # 3. For silo root pages, link to silo's first few entries
        if not mini and not new_links:
            silo_slugs = silo_groups.get(silo, [])
            for s in sorted(silo_slugs):
                if s != slug and len(new_links) < 4:
                    new_links.append(s)

        if new_links:
            data['fm']['sisaisetLinkit'] = new_links
            changed = True

    if changed:
        yaml_fm = yaml.dump(data['fm'], allow_unicode=True, default_flow_style=False, sort_keys=False)
        with open(data['file'], 'w', encoding='utf-8') as f:
            f.write('---\n')
            f.write(yaml_fm)
            f.write('---')
            f.write(data['body'])
        updated += 1
        print(f'LINKS ADDED: {slug} -> {data["fm"]["sisaisetLinkit"]}')

# Now fix orphans by ensuring anchor pages link to their sub-pages
# Re-read all pages to get updated links
pages2 = {}
for f in sorted(files):
    with open(f, 'r', encoding='utf-8') as fh:
        content = fh.read()
    parts = content.split('---', 2)
    if len(parts) < 3: continue
    try: fm = yaml.safe_load(parts[1])
    except: continue
    slug = fm.get('slug', '')
    pages2[slug] = {'file': f, 'fm': fm, 'body': parts[2], 'links': fm.get('sisaisetLinkit', []) or []}

incoming = defaultdict(int)
for slug, data in pages2.items():
    for link in data['links']:
        incoming[link] += 1

orphans = [s for s in all_slugs if incoming[s] == 0]
print(f'\nRemaining orphans: {len(orphans)}')

# For each orphan, find the most logical parent and add a link
orphan_fixes = 0
for orphan in sorted(orphans):
    # Find which page should link to this orphan
    orphan_parts = orphan.split('/')
    # Try parent slug
    if len(orphan_parts) >= 3:
        parent = '/'.join(orphan_parts[:2])
        if parent in pages2:
            links = pages2[parent]['fm'].get('sisaisetLinkit', []) or []
            if orphan not in links:
                links.append(orphan)
                pages2[parent]['fm']['sisaisetLinkit'] = links
                yaml_fm = yaml.dump(pages2[parent]['fm'], allow_unicode=True, default_flow_style=False, sort_keys=False)
                with open(pages2[parent]['file'], 'w', encoding='utf-8') as f:
                    f.write('---\n')
                    f.write(yaml_fm)
                    f.write('---')
                    f.write(pages2[parent]['body'])
                orphan_fixes += 1
                print(f'ORPHAN FIX: {parent} now links to {orphan}')
    elif len(orphan_parts) == 2:
        # Silo-level page, link from silo root or technology root
        silo_data = pages.get(orphan, {})
        silo_num = silo_data.get('silo', 0) if silo_data else 0
        # Find the silo root page
        if silo_num == 3:
            root = 'kameravalvonta/teknologia'
        elif silo_num == 4:
            root = 'kameravalvonta/gdpr'
        elif silo_num == 6:
            root = 'kameravalvonta/hinta'
        else:
            root = None
        if root and root in pages2 and root != orphan:
            links = pages2[root]['fm'].get('sisaisetLinkit', []) or []
            if orphan not in links:
                links.append(orphan)
                pages2[root]['fm']['sisaisetLinkit'] = links
                yaml_fm = yaml.dump(pages2[root]['fm'], allow_unicode=True, default_flow_style=False, sort_keys=False)
                with open(pages2[root]['file'], 'w', encoding='utf-8') as f:
                    f.write('---\n')
                    f.write(yaml_fm)
                    f.write('---')
                    f.write(pages2[root]['body'])
                orphan_fixes += 1
                print(f'ORPHAN FIX: {root} now links to {orphan}')

print(f'\n{updated} pages got new links, {orphan_fixes} orphan fixes applied')
