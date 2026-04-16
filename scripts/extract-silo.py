"""Generic silo extractor. Usage: python extract-silo.py <silo_number>"""
import zipfile, xml.etree.ElementTree as ET, os, re, sys, yaml

SILO_NUM = int(sys.argv[1]) if len(sys.argv) > 1 else 2

# Silo slug prefixes
SILO_CONFIG = {
    1: {
        'roots': ['kameravalvonta', 'kameravalvonta/liiketoimintadata-analytiikka', 'kameravalvonta/etakaytto'],
        'prefixes': [
            'kameravalvonta/yritykselle', 'kameravalvonta/pienyrityksille',
            'kameravalvonta/myymalan-', 'kameravalvonta/apteekkeihin',
            'kameravalvonta/ravintoloihin', 'kameravalvonta/oppilaitoksiin',
            'kameravalvonta/maatiloille', 'kameravalvonta/hoivakodeille',
            'kameravalvonta/palveluasumiseen',
        ],
    },
    2: {
        'roots': [],
        'prefixes': [
            'kameravalvonta/vaativat-ymparistot',
            'kameravalvonta/teollisuuteen',
            'kameravalvonta/logistiikkaan-ja-varastoihin',
            'kameravalvonta/kriittiseen-infrastruktuuriin',
            'kameravalvonta/satamiin',
            'kameravalvonta/aluevalvontaan-ja-ulkotiloihin',
            'kameravalvonta/palotorjunta-lampokameroilla',
            'kameravalvonta/kiertotalouden-yleiskohteet',
            'kameravalvonta/kierratyspisteet-ja-lajitteluasemat',
            'kameravalvonta/kylmaasemat-ja-itsepalvelupisteet',
            'kameravalvonta/itsepalvelymyymalat-24-7',
        ],
    },
    3: {
        'roots': ['kameravalvonta/teknologia'],
        'prefixes': [
            'kameravalvonta/ai-kameravalvonta',
            'kameravalvonta/vsaas-',
            'kameravalvonta/pilvi-ja-hybridi',
            'kameravalvonta/lampokamerat',
            'kameravalvonta/ptz-kamerat',
            'kameravalvonta/lpr-anpr',
            'kameravalvonta/henkiloturvakamerat',
            'kameravalvonta/kasvojentunnistus',
            'kameravalvonta/videoanalytiikka',
            'kameravalvonta/automaatiot-ja-halytykset',
            'kameravalvonta/verkkotekniikka-ja-tietoturva',
            'kameravalvonta/tallennus-ja-sailytysratkaisut',
            'kameravalvonta/integraatiot-ja-rajapinnat',
            'kameravalvonta/etahallinta-ilman-avoimia-portteja',
            'kameravalvonta/kayttooikeudet-ja-roolit',
        ],
    },
    4: {
        'roots': [],
        'prefixes': [
            'kameravalvonta/gdpr',
            'kameravalvonta/tyopaikalla',
            'kameravalvonta/laki-suomessa',
            'kameravalvonta/dpia-ja-riskienarviointi',
            'kameravalvonta/oikeutettu-etu',
            'kameravalvonta/informointi-ja-kyltit',
            'kameravalvonta/tallenteiden-luovutus',
            'kameravalvonta/sailytysajat-ja-poistokaytannot',
            'kameravalvonta/rekisteroidyn-oikeudet',
        ],
    },
    5: {
        'roots': [],
        'prefixes': [
            'kameravalvonta/varsinais-suomi',
            'kameravalvonta/turku',
            'kameravalvonta/helsinki',
            'kameravalvonta/tampere',
        ],
    },
    6: {
        'roots': [],
        'prefixes': [
            'kameravalvonta/hinta',
            'kameravalvonta/leasing-ja-palvelumallit',
            'kameravalvonta/lisapalvelut-omiin-kameroihin',
            'kameravalvonta/kameravalvonnan-paivittaminen',
            'kameravalvonta/huolto-yllapito-ja-elinkaaripalvelu',
            'kameravalvonta/tallennuskapasiteetin-laajennus',
            'kameravalvonta/kartoitus-ja-kuntotarkastus',
        ],
    },
}

# --- Parse Word doc ---
z = zipfile.ZipFile('D:/000_securityfi-site/source/2026 Sisältö Final KAIKKI_1.3.docx')
doc = ET.parse(z.open('word/document.xml'))
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

output = []
for p in doc.findall('.//w:p', ns):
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

    is_faq_page = result.get('slug', '').rstrip('/').endswith('/faq')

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

        # FAQ section header (like "1.1.7 FAQ")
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

    result['aiVastaus'] = ai_vastaus
    result['cta'] = cta
    result['linkit'] = linkit
    result['faq'] = faq_items
    result['content'] = '\n\n'.join(content_lines)

    return result


# --- Filter pages for this silo ---
cfg = SILO_CONFIG[SILO_NUM]
silo_pages = []
for page in pages:
    raw = page['raw']
    slug = ''
    if 'Slug:' in raw:
        rest = raw.split('Slug:', 1)[1]
        if 'H1:' in rest:
            slug = rest.split('H1:', 1)[0].strip().strip('/')

    is_root = slug in cfg.get('roots', [])
    is_prefix = any(slug.startswith(p) for p in cfg.get('prefixes', []))

    if is_root or is_prefix:
        silo_pages.append(page)

print(f'Silo {SILO_NUM} pages found: {len(silo_pages)}')

base_dir = f'D:/000_securityfi-site/src/content/sivut/silo-{SILO_NUM}'
os.makedirs(base_dir, exist_ok=True)

for i, page in enumerate(silo_pages):
    parsed = parse_page(page)
    if 'slug' not in parsed:
        print(f'SKIP page {i}: no slug')
        continue

    slug = parsed['slug']
    filename = slug.replace('kameravalvonta/', '').replace('/', '--') or 'kameravalvonta'
    filename = filename.rstrip('-')

    # Determine minisilo from second slug segment
    slug_parts = slug.replace('kameravalvonta/', '').split('/')
    mini_silo = slug_parts[0] if slug_parts[0] else ''

    fm = {
        'title': parsed.get('h1', ''),
        'metaTitle': parsed.get('metaTitle', ''),
        'metaDescription': parsed.get('metaDescription', ''),
        'h1': parsed.get('h1', ''),
        'slug': slug,
        'silo': SILO_NUM,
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
    print(f'OK: {filename}.md ({len(content)} chars, faq: {faq_count})')

print(f'\nDone! Silo {SILO_NUM}: {len(silo_pages)} pages processed.')
