"""Fix meta title duplicates for analytiikka and etakaytto pages."""
import yaml, glob, os

base = 'D:/000_securityfi-site/src/content/sivut'

# New differentiated meta titles for liiketoimintadata-analytiikka pages
ANALYTIIKKA_TITLES = {
    'kameravalvonta/liiketoimintadata-analytiikka': 'Liiketoimintadata ja analytiikka kameravalvonnassa',
    'kameravalvonta/yritykselle/liiketoimintadata-analytiikka': 'Yrityksen kameravalvonnan data – asiakasvirrat, hävikki ja resursointi',
    'kameravalvonta/pienyrityksille/liiketoimintadata-analytiikka': 'Pienyrityksen kameradata – yksinkertainen analytiikka arjen tueksi',
    'kameravalvonta/myymalan-kameravalvonta/liiketoimintadata-analytiikka': 'Myymälän analytiikka – kävijävirrat, hävikkidata ja ruuhkahuiput',
    'kameravalvonta/apteekkeihin/liiketoimintadata-analytiikka': 'Apteekin kameravalvonnan analytiikka – palvelutiski, jonot ja asiointi',
    'kameravalvonta/ravintoloihin/liiketoimintadata-analytiikka': 'Ravintolan kameravalvonnan analytiikka – iltatoiminta, ruuhkat ja resurssit',
    'kameravalvonta/oppilaitoksiin-ja-kouluihin/liiketoimintadata-analytiikka': 'Oppilaitoksen kameravalvonnan analytiikka – tilankäyttö ja turvallisuusdata',
    'kameravalvonta/maatiloille-ja-maatalouteen/liiketoimintadata-analytiikka': 'Maatilan kameravalvonnan data – piha-aktiivisuus, koneet ja poikkeamat',
    'kameravalvonta/hoivakodeille/liiketoimintadata-analytiikka': 'Hoivakodin analytiikka – avuntarve, resurssit ja tilannekuva',
    'kameravalvonta/palveluasumiseen/liiketoimintadata-analytiikka': 'Palveluasumisen analytiikka – kulkureitit, kuormitus ja tilankäyttö',
    'kameravalvonta/vaativat-ymparistot/liiketoimintadata-analytiikka': 'Vaativien kohteiden analytiikka – prosessidata ja turvallisuusmittarit',
    'kameravalvonta/teollisuuteen/liiketoimintadata-analytiikka': 'Teollisuuden kameravalvonnan data – tuotanto, turvallisuus ja logistiikka',
    'kameravalvonta/logistiikkaan-ja-varastoihin/liiketoimintadata-analytiikka': 'Logistiikan kameravalvonnan analytiikka – lastaus, reklamaatiot ja ajodata',
    'kameravalvonta/kriittiseen-infrastruktuuriin/liiketoimintadata-analytiikka': 'Kriittisen infrastruktuurin analytiikka – hälytyskorrelaatio ja lokidata',
    'kameravalvonta/satamiin/liiketoimintadata-analytiikka': 'Sataman kameravalvonnan data – liikenne, kontit ja ISPS-dokumentointi',
    'kameravalvonta/aluevalvontaan-ja-ulkotiloihin/liiketoimintadata-analytiikka': 'Aluevalvonnan analytiikka – liikekuviot, ajoneuvovirrat ja poikkeamat',
    'kameravalvonta/palotorjunta-lampokameroilla/liiketoimintadata-analytiikka': 'Lämpökameradatan analytiikka – lämpötrendit, hälytykset ja riskipisteet',
    'kameravalvonta/kiertotalouden-yleiskohteet/liiketoimintadata-analytiikka': 'Kiertotalouden kameravalvonnan data – materiaalivirrat ja poikkeamat',
    'kameravalvonta/kierratyspisteet-ja-lajitteluasemat/liiketoimintadata-analytiikka': 'Kierrätyspisteiden analytiikka – täyttöaste, väärinkäyttö ja volyymi',
    'kameravalvonta/kylmaasemat-ja-itsepalvelupisteet/liiketoimintadata-analytiikka': 'Kylmäaseman kameravalvonnan data – asiointi, tankkaus ja poikkeamat',
    'kameravalvonta/itsepalvelymyymalat-24-7/liiketoimintadata-analytiikka': 'Itsepalvelumyymälän analytiikka – asiointikuviot, väärinkäyttö ja konversio',
}

# New differentiated meta titles for etakaytto pages
ETAKAYTTO_TITLES = {
    'kameravalvonta/etakaytto': 'Kameravalvonnan etäkäyttö mobiililla ja tietokoneella',
    'kameravalvonta/yritykselle/etakaytto': 'Yrityksen kameravalvonnan etäkäyttö – roolit, mobiili ja hallinta',
    'kameravalvonta/pienyrityksille/etakaytto': 'Pienyrityksen kameravalvonnan etäkäyttö – helppo aloitus ilman IT-tukea',
    'kameravalvonta/myymalan-kameravalvonta/etakaytto': 'Myymälän kameroiden etäkäyttö – hälytykset, tallenteet ja mobiili',
    'kameravalvonta/apteekkeihin/etakaytto': 'Apteekin kameravalvonnan etäkäyttö – uhkatilanteet ja lääketurva',
    'kameravalvonta/ravintoloihin/etakaytto': 'Ravintolan kameroiden etäkäyttö – iltatoiminta ja kassavalvonta',
    'kameravalvonta/oppilaitoksiin-ja-kouluihin/etakaytto': 'Oppilaitoksen kameravalvonnan etäkäyttö – turvallisuusvastuut ja tilannekuva',
    'kameravalvonta/maatiloille-ja-maatalouteen/etakaytto': 'Maatilan kameroiden etäkäyttö – piha, navetta ja pellot puhelimella',
    'kameravalvonta/hoivakodeille/etakaytto': 'Hoivakodin kameravalvonnan etäkäyttö – vastuuhenkilöt ja keskitetty näkymä',
    'kameravalvonta/palveluasumiseen/etakaytto': 'Palveluasumisen kameroiden etäkäyttö – ketjuhallinta ja tilannekuva',
    'kameravalvonta/vaativat-ymparistot/etakaytto': 'Vaativien kohteiden kameravalvonnan etähallinta ja operaattorinäkymä',
    'kameravalvonta/teollisuuteen/etakaytto': 'Teollisuuden kameravalvonnan etäkäyttö – tuotantolinjat ja turva-alueet',
    'kameravalvonta/logistiikkaan-ja-varastoihin/etakaytto': 'Logistiikan kameroiden etähallinta – lastaus, varastot ja kuljetukset',
    'kameravalvonta/kriittiseen-infrastruktuuriin/etakaytto': 'Kriittisen infrastruktuurin kameravalvonnan etähallinta ja lokitus',
    'kameravalvonta/satamiin/etakaytto': 'Sataman kameravalvonnan etähallinta – ISPS, liikenne ja perimetri',
    'kameravalvonta/aluevalvontaan-ja-ulkotiloihin/etakaytto': 'Ulkotilojen kameravalvonnan etäkäyttö – pihat, portit ja alueet',
    'kameravalvonta/palotorjunta-lampokameroilla/etakaytto': 'Lämpökameravalvonnan etähallinta – hälytykset ja reaaliaikainen kuva',
    'kameravalvonta/kiertotalouden-yleiskohteet/etakaytto': 'Kiertotalouskohteiden kameravalvonnan etäkäyttö – poikkeamat ja hälytykset',
    'kameravalvonta/kylmaasemat-ja-itsepalvelupisteet/etakaytto': 'Kylmäaseman kameroiden etäkäyttö – yövalvonta ja automaatiot',
    'kameravalvonta/itsepalvelymyymalat-24-7/etakaytto': 'Itsepalvelumyymälän kameroiden etähallinta – 24/7 valvonta ja reagointi',
}

# Also fix FAQ meta titles that are too similar
FAQ_TITLES = {
    'kameravalvonta/yritykselle/faq': 'Kameravalvonta yritykselle – vastaukset yleisimpiin kysymyksiin',
    'kameravalvonta/pienyrityksille/faq': 'Pienyrityksen kameravalvonta – FAQ ja käytännön neuvot',
    'kameravalvonta/apteekkeihin/faq': 'Apteekin kameravalvonta – FAQ tietosuojasta ja toteutuksesta',
    'kameravalvonta/satamiin/faq': 'Sataman kameravalvonta – FAQ ISPS-vaatimuksista ja toteutuksesta',
    'kameravalvonta/oppilaitoksiin-ja-kouluihin/faq': 'Oppilaitoksen kameravalvonta – FAQ turvallisuudesta ja yksityisyydestä',
}

ALL_UPDATES = {**ANALYTIIKKA_TITLES, **ETAKAYTTO_TITLES, **FAQ_TITLES}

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

    slug = fm.get('slug', '')
    if slug in ALL_UPDATES:
        new_title = ALL_UPDATES[slug]
        old_title = fm.get('metaTitle', '')
        if old_title != new_title:
            fm['metaTitle'] = new_title
            yaml_fm = yaml.dump(fm, allow_unicode=True, default_flow_style=False, sort_keys=False)
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write('---\n')
                f.write(yaml_fm)
                f.write('---')
                f.write(parts[2])
            print(f'UPDATED: {slug}')
            print(f'  OLD: {old_title}')
            print(f'  NEW: {new_title}')
            updated += 1

print(f'\nDone! {updated} meta titles updated.')
