import zipfile, xml.etree.ElementTree as ET, os, re, yaml

z = zipfile.ZipFile('D:/000_securityfi-site/source/2026 Sisältö Final KAIKKI_1.3.docx')
doc = ET.parse(z.open('word/document.xml'))
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

paragraphs = doc.findall('.//w:p', ns)
output = []
for p in paragraphs:
    texts = []
    for r in p.findall('.//w:r', ns):
        for t in r.findall('w:t', ns):
            if t.text:
                texts.append(t.text)
    line = ''.join(texts).strip()
    if line:
        output.append(line)

# Parse pages between Slug: markers
pages = []
current = None
for line in output:
    if 'Slug:' in line[:20] or line.startswith('Slug:'):
        if current:
            pages.append(current)
        current = {'raw': line, 'lines': []}
    elif current is not None:
        current['lines'].append(line)
if current:
    pages.append(current)


def parse_page(page):
    raw = page['raw']
    result = {}

    # Extract slug, H1, meta title, meta description
    if 'Slug:' in raw:
        rest = raw.split('Slug:', 1)[1]
        if 'H1:' in rest:
            result['slug'] = rest.split('H1:', 1)[0].strip().strip('/')
            rest2 = rest.split('H1:', 1)[1]
            if 'Meta title:' in rest2:
                result['h1'] = rest2.split('Meta title:', 1)[0].strip()
                rest3 = rest2.split('Meta title:', 1)[1]
                if 'Meta description:' in rest3:
                    result['metaTitle'] = rest3.split('Meta description:', 1)[0].strip()
                    result['metaDescription'] = rest3.split('Meta description:', 1)[1].strip()

    content_lines = []
    ai_vastaus = ''
    cta = {}
    linkit = []
    faq_items = []
    in_links = False
    in_faq = False
    current_q = None

    # Check if this is a FAQ page by slug
    is_faq_page = result.get('slug', '').rstrip('/').endswith('/faq') or result.get('slug', '').rstrip('/').endswith('/faq/')

    for line in page['lines']:
        # AI-vastausblokki
        if line.startswith('AI-vastausblokki'):
            ai_vastaus = line.replace('AI-vastausblokki', '', 1).strip()
            in_links = False
            in_faq = False
            continue

        # CTA
        if line.startswith('CTA') and 'Otsikko:' in line:
            cta_text = line
            if cta_text.startswith('CTAOtsikko:'):
                cta_text = cta_text[3:]
            elif cta_text.startswith('CTA'):
                cta_text = cta_text[3:]

            if 'Otsikko:' in cta_text and 'Teksti:' in cta_text and 'Painike:' in cta_text:
                cta['otsikko'] = cta_text.split('Otsikko:', 1)[1].split('Teksti:', 1)[0].strip()
                cta['teksti'] = cta_text.split('Teksti:', 1)[1].split('Painike:', 1)[0].strip()
                cta['painike'] = cta_text.split('Painike:', 1)[1].strip()
            in_links = False
            in_faq = False
            continue

        # Internal links section
        if re.match(r'^Sis.inen linkitys', line) and len(line) < 40:
            in_links = True
            in_faq = False
            continue

        if in_links:
            link = line.strip().strip('/')
            if link and 'kameravalvonta' in link:
                linkit.append(link)
                continue
            else:
                in_links = False

        # FAQ section header (like "1.1.7 FAQ") or FAQ page itself
        if re.match(r'^\d+\.\d+\.?\d* FAQ', line):
            in_faq = True
            continue

        # On FAQ pages, try to parse Q?A pairs from content lines too
        if is_faq_page and not in_faq and not in_links:
            if '?' in line and len(line) > 30:
                q_mark_pos = line.index('?')
                question = line[:q_mark_pos + 1].strip()
                answer = line[q_mark_pos + 1:].strip()
                if question and answer and len(question) > 10:
                    faq_items.append({'kysymys': question, 'vastaus': answer})
                    continue

        # FAQ questions and answers - format is "Question?Answer" on same line
        if in_faq:
            # Skip meta/structural lines
            if line.startswith('H') or line.startswith('CTA') or line.startswith('AI-'):
                in_faq = False
            elif '?' in line and len(line) > 20:
                q_mark_pos = line.index('?')
                question = line[:q_mark_pos + 1].strip()
                answer = line[q_mark_pos + 1:].strip()
                if question and answer:
                    faq_items.append({'kysymys': question, 'vastaus': answer})
                continue
            elif line.startswith('Sis') and 'linkitys' in line:
                in_faq = False
                in_links = True
                continue
            else:
                content_lines.append(line)
                continue

        # Headings
        if line.startswith('H2:'):
            content_lines.append('## ' + line.split(':', 1)[1].strip())
            continue
        if line.startswith('H3:'):
            content_lines.append('### ' + line.split(':', 1)[1].strip())
            continue

        # Johdanto prefix
        if line.startswith('Johdanto'):
            content_lines.append(line.replace('Johdanto', '', 1).strip())
            continue

        # Skip section numbers like "1.0.0 Kameravalvonta"
        if re.match(r'^\d+\.\d+\.?\d*\s', line) and len(line) < 60:
            continue

        # Regular content
        if line and not in_faq:
            content_lines.append(line)

    if current_q:
        faq_items.append(current_q)

    result['aiVastaus'] = ai_vastaus
    result['cta'] = cta
    result['linkit'] = linkit
    result['faq'] = faq_items
    result['content'] = '\n\n'.join(content_lines)

    return result


# Filter Silo 1 pages
silo1_prefixes = [
    'kameravalvonta/yritykselle', 'kameravalvonta/pienyrityksille',
    'kameravalvonta/myymalan-', 'kameravalvonta/apteekkeihin',
    'kameravalvonta/ravintoloihin', 'kameravalvonta/oppilaitoksiin',
    'kameravalvonta/maatiloille', 'kameravalvonta/hoivakodeille',
    'kameravalvonta/palveluasumiseen'
]
silo1_roots = ['kameravalvonta', 'kameravalvonta/liiketoimintadata-analytiikka', 'kameravalvonta/etakaytto']

silo1_pages = []
for page in pages:
    raw = page['raw']
    slug = ''
    if 'Slug:' in raw:
        rest = raw.split('Slug:', 1)[1]
        if 'H1:' in rest:
            slug = rest.split('H1:', 1)[0].strip().strip('/')

    is_root = slug in silo1_roots
    is_mini = any(slug.startswith(p) for p in silo1_prefixes)

    if is_root or is_mini:
        silo1_pages.append(page)

print(f'Silo 1 pages found: {len(silo1_pages)}')

base_dir = 'D:/000_securityfi-site/src/content/sivut/silo-1'
os.makedirs(base_dir, exist_ok=True)

for i, page in enumerate(silo1_pages):
    parsed = parse_page(page)
    if 'slug' not in parsed:
        print(f'SKIP page {i}: no slug')
        continue

    slug = parsed['slug']
    filename = slug.replace('kameravalvonta/', '').replace('/', '--') or 'kameravalvonta'
    filename = filename.rstrip('-')

    # Determine minisilo
    mini_silo = ''
    for prefix in ['yritykselle', 'pienyrityksille', 'myymalan-kameravalvonta', 'apteekkeihin',
                    'ravintoloihin', 'oppilaitoksiin-ja-kouluihin', 'maatiloille-ja-maatalouteen',
                    'hoivakodeille', 'palveluasumiseen']:
        if prefix in slug:
            mini_silo = prefix
            break

    fm = {
        'title': parsed.get('h1', ''),
        'metaTitle': parsed.get('metaTitle', ''),
        'metaDescription': parsed.get('metaDescription', ''),
        'h1': parsed.get('h1', ''),
        'slug': slug,
        'silo': 1,
        'jarjestys': i,
        'aiVastaus': parsed.get('aiVastaus', ''),
        'ctaOtsikko': parsed.get('cta', {}).get('otsikko', 'Pyydä kartoitus'),
        'ctaTeksti': parsed.get('cta', {}).get('teksti', 'Ota yhteyttä ja saat räätälöidyn ehdotuksen.'),
        'ctaPainike': parsed.get('cta', {}).get('painike', 'Pyydä kartoitus'),
        'sisaisetLinkit': parsed.get('linkit', []),
        'faq': parsed.get('faq', []),
    }
    if mini_silo:
        fm['miniSilo'] = mini_silo

    # Build YAML front matter manually for safety
    content = parsed.get('content', '')

    try:
        yaml_fm = yaml.dump(fm, allow_unicode=True, default_flow_style=False, sort_keys=False)
    except Exception as e:
        print(f'YAML ERROR for {filename}: {e}')
        continue

    filepath = os.path.join(base_dir, f'{filename}.md')
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write('---\n')
        f.write(yaml_fm)
        f.write('---\n\n')
        f.write(content)

    faq_count = len(fm['faq'])
    print(f'OK: {filename}.md (content: {len(content)} chars, faq: {faq_count})')

print(f'\nDone! {len(silo1_pages)} pages processed.')
