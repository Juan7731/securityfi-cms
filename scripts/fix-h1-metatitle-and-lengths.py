"""Fix H1===metaTitle identity, trim long meta titles/descriptions."""
import yaml, glob, os, re

base = 'D:/000_securityfi-site/src/content/sivut'
files = glob.glob(os.path.join(base, '**/*.md'), recursive=True)

updated = 0
for filepath in sorted(files):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    parts = content.split('---', 2)
    if len(parts) < 3:
        continue
    try:
        fm = yaml.safe_load(parts[1])
    except:
        continue

    changed = False
    slug = fm.get('slug', '')
    h1 = fm.get('h1', '')
    mt = fm.get('metaTitle', '')
    md = fm.get('metaDescription', '')

    # Fix H1 === metaTitle by adding a differentiating suffix to metaTitle
    if h1 and mt and h1 == mt:
        silo = fm.get('silo', 0)
        mini = fm.get('miniSilo', '')

        # Determine appropriate suffix based on content type
        if '/faq' in slug:
            new_mt = mt  # FAQ titles are already descriptive, skip
        elif 'laki' in slug or 'gdpr' in slug:
            new_mt = mt + ' – vaatimukset ja käytäntö'
        elif 'analytiikka' in slug:
            new_mt = mt + ' – hyödyt ja käyttö'
        elif 'etakaytto' in slug or 'etakaytto' in mt.lower():
            new_mt = mt + ' – mobiili ja hallinta'
        elif 'hinta' in slug:
            new_mt = mt + ' – kustannukset ja mallit'
        elif 'turvallisuus' in slug or 'turvallisuus' in mt.lower():
            new_mt = mt + ' – ratkaisut ja käytännöt'
        elif 'piha' in slug or 'ulko' in slug or 'alue' in slug:
            new_mt = mt + ' – toteutus ja suunnittelu'
        elif 'ilkivalta' in slug or 'varkau' in slug or 'dumppaus' in slug:
            new_mt = mt + ' – ehkäisy ja todentaminen'
        elif 'integraatio' in slug or 'automaatio' in slug:
            new_mt = mt + ' – toteutus ja yhteensopivuus'
        elif 'hallinta' in slug or 'ketju' in slug:
            new_mt = mt + ' – käytäntö ja toteutus'
        elif 'dokumentointi' in slug or 'lokitus' in slug:
            new_mt = mt + ' – vaatimukset ja toteutus'
        elif 'viranomais' in slug or 'saantely' in slug:
            new_mt = mt + ' – vaatimukset'
        elif silo == 5:
            new_mt = mt + ' – palvelut ja asennus'
        elif silo == 6:
            new_mt = mt + ' – vaihtoehdot ja hinnoittelu'
        elif silo == 3:
            new_mt = mt + ' – ominaisuudet ja käyttö'
        elif silo == 4:
            new_mt = mt + ' – opas'
        else:
            new_mt = mt + ' – opas ja ratkaisut'

        # If new title is too long, use shorter suffix
        if len(new_mt) > 65:
            # Try shorter suffixes
            short_suffixes = [' | opas', ' | FAQ', ' | arvio', ' | ratkaisu']
            for sfx in short_suffixes:
                candidate = mt + sfx
                if len(candidate) <= 65:
                    new_mt = candidate
                    break
            else:
                # Truncate the original title and add suffix
                max_base = 55
                if len(mt) > max_base:
                    # Find a good cut point
                    cut = mt[:max_base].rfind(' ')
                    if cut > 30:
                        new_mt = mt[:cut] + ' | opas'
                    else:
                        new_mt = mt[:max_base] + '…'
                else:
                    new_mt = mt + ' | opas'

        if new_mt != mt:
            fm['metaTitle'] = new_mt
            changed = True

    # Fix meta titles > 65 chars (for non-H1-identical ones too)
    mt = fm.get('metaTitle', '')
    if len(mt) > 65:
        # Try to shorten by removing common filler words
        shortened = mt
        # Remove " kameravalvonnassa" if it makes it short enough
        replacements = [
            (' kameravalvonnassa', ''),
            (' kameravalvonnalla', ''),
            (' kameravalvonnan', ''),
            (' – opas ja ratkaisut', ' | opas'),
            (' – vaatimukset ja käytäntö', ' | laki'),
            (' – hyödyt ja käyttö', ' | data'),
            (' – mobiili ja hallinta', ''),
            (' – toteutus ja suunnittelu', ''),
            (' – ehkäisy ja todentaminen', ''),
            (' – toteutus ja yhteensopivuus', ''),
            (' – käytäntö ja toteutus', ''),
            (' – vaatimukset ja toteutus', ''),
            (' – ominaisuudet ja käyttö', ''),
            (' – palvelut ja asennus', ''),
            (' – vaihtoehdot ja hinnoittelu', ''),
        ]
        for old, new in replacements:
            if old in shortened:
                candidate = shortened.replace(old, new, 1)
                if len(candidate) <= 65 and len(candidate) >= 20:
                    shortened = candidate
                    break

        if len(shortened) > 65:
            # Hard truncate at word boundary
            cut = shortened[:62].rfind(' ')
            if cut > 30:
                shortened = shortened[:cut] + '…'
            else:
                shortened = shortened[:62] + '…'

        if shortened != fm['metaTitle']:
            fm['metaTitle'] = shortened
            changed = True

    # Fix meta descriptions > 160 chars
    md = fm.get('metaDescription', '')
    if len(md) > 160:
        # Truncate at sentence boundary or word boundary
        cut = md[:157].rfind('. ')
        if cut > 100:
            fm['metaDescription'] = md[:cut+1]
        else:
            cut = md[:155].rfind(' ')
            if cut > 100:
                fm['metaDescription'] = md[:cut] + '.'
            else:
                fm['metaDescription'] = md[:155] + '.'
        changed = True

    if changed:
        yaml_fm = yaml.dump(fm, allow_unicode=True, default_flow_style=False, sort_keys=False)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write('---\n')
            f.write(yaml_fm)
            f.write('---')
            f.write(parts[2])
        updated += 1

print(f'{updated} files updated')
