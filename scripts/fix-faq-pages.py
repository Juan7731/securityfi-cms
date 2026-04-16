"""Add AI-vastausblokki and CTA to FAQ pages that are missing them."""
import os, yaml, glob

base = 'D:/000_securityfi-site/src/content/sivut'

# AI-vastausblokki and CTA content for each FAQ page (by slug pattern)
FAQ_SUPPLEMENTS = {
    'yritykselle': {
        'aiVastaus': 'Yrityksen kameravalvonnan yleisimmät kysymykset koskevat laillisuutta, kustannuksia, etäkäyttöä, tallennusta ja GDPR-vaatimuksia. Oikein toteutettu järjestelmä on laillinen, kustannustehokas ja palvelee arjen turvallisuutta ilman turhaa monimutkaisuutta.',
        'ctaOtsikko': 'Eikö vastausta löytynyt?',
        'ctaTeksti': 'Kysy suoraan asiantuntijalta – saat vastauksen yrityksesi tilanteeseen.',
        'ctaPainike': 'Ota yhteyttä',
    },
    'pienyrityksille': {
        'aiVastaus': 'Pienyrityksen kameravalvonnassa yleisimmät kysymykset liittyvät hintaan, helppokäyttöisyyteen, laillisuuteen ja siihen, riittääkö kevyt ratkaisu. Useimmille pienyrityksille sopii kompakti järjestelmä, joka on helppo ottaa käyttöön ilman IT-osaamista.',
        'ctaOtsikko': 'Haluatko tarkemman arvion?',
        'ctaTeksti': 'Kerro kohteesi ja saat ehdotuksen, joka sopii pienyrityksen budjettiin.',
        'ctaPainike': 'Pyydä arvio',
    },
    'myymalan-kameravalvonta': {
        'aiVastaus': 'Myymälän kameravalvonnassa yleisimmät kysymykset koskevat hävikin hallintaa, henkilöstön oikeuksia, kassavalvontaa ja analytiikan hyötyjä. Oikein kohdistettu järjestelmä vähentää hävikkiä ja nopeuttaa poikkeamien selvitystä.',
        'ctaOtsikko': 'Tarvitsetko apua myymälän kameravalvontaan?',
        'ctaTeksti': 'Saat ehdotuksen, joka kohdistuu juuri myymäläsi riskipisteisiin.',
        'ctaPainike': 'Pyydä myymäläkartoitus',
    },
    'apteekkeihin': {
        'aiVastaus': 'Apteekin kameravalvonnassa keskeisimmät kysymykset liittyvät lääketurvallisuuteen, asiakas- ja myyntialueiden valvontaan, GDPR-vaatimuksiin ja uhkatilanteiden dokumentointiin. Apteekin järjestelmä vaatii erityistä huolellisuutta tietosuojan ja sääntelyvaatimusten vuoksi.',
        'ctaOtsikko': 'Kysyttävää apteekin kameravalvonnasta?',
        'ctaTeksti': 'Saat arvion, joka huomioi apteekin erityisvaatimukset.',
        'ctaPainike': 'Pyydä apteekkikartoitus',
    },
    'ravintoloihin': {
        'aiVastaus': 'Ravintolan kameravalvonnassa yleisimmät kysymykset koskevat ilta- ja yötoiminnan turvaa, kassojen valvontaa, henkilöstön oikeuksia, varastoalueiden seurantaa ja analytiikan hyötyjä. Toimiva järjestelmä tukee järjestyksenvalvontaa ja vähentää hävikkiä.',
        'ctaOtsikko': 'Tarvitsetko ravintolakohtaisen ratkaisun?',
        'ctaTeksti': 'Saat ehdotuksen, joka sopii ravintolan toimintaympäristöön.',
        'ctaPainike': 'Pyydä ravintolakartoitus',
    },
    'oppilaitoksiin-ja-kouluihin': {
        'aiVastaus': 'Oppilaitoksen kameravalvonnassa yleisimmät kysymykset koskevat kouluturvallisuutta, oppilaiden yksityisyyttä, GDPR-vaatimuksia, häiriötilanteiden dokumentointia ja ennaltaehkäisyn mahdollisuuksia. Oppilaitoksessa kameravalvonta on aina tasapainottelua turvallisuuden ja yksityisyyden välillä.',
        'ctaOtsikko': 'Kysyttävää oppilaitoksen kameravalvonnasta?',
        'ctaTeksti': 'Saat arvion, joka huomioi oppilaitoksen erityisvaatimukset.',
        'ctaPainike': 'Pyydä oppilaitoskartoitus',
    },
    'maatiloille-ja-maatalouteen': {
        'aiVastaus': 'Maatilan kameravalvonnassa yleisimmät kysymykset liittyvät piha-alueiden ja koneiden suojaamiseen, rakennusten valvontaan, ilkivallan ehkäisyyn ja etähallintaan. Maatilalla kameravalvonta korvaa usein puuttuvan fyysisen läsnäolon ja tuo jäljitettävyyttä syrjäisiin kohteisiin.',
        'ctaOtsikko': 'Tarvitsetko maatilakohtaisen ratkaisun?',
        'ctaTeksti': 'Saat ehdotuksen, joka sopii maatilan olosuhteisiin ja riskeihin.',
        'ctaPainike': 'Pyydä maatilakartoitus',
    },
    'hoivakodeille': {
        'aiVastaus': 'Hoivakodin kameravalvonnassa yleisimmät kysymykset koskevat asukkaiden yksityisyyttä, GDPR-vaatimuksia, ulkoalueiden turvaa, lääketurvallisuuden dokumentointia ja keskitettyä hallintaa. Hoivakodissa kameravalvonta vaatii erityistä herkkyyttä yksilönsuojan vuoksi.',
        'ctaOtsikko': 'Kysyttävää hoivakodin kameravalvonnasta?',
        'ctaTeksti': 'Saat arvion, joka huomioi hoivakodin erityisvaatimukset ja sääntelykehyksen.',
        'ctaPainike': 'Pyydä hoivakotikartoitus',
    },
    'palveluasumiseen': {
        'aiVastaus': 'Palveluasumisen kameravalvonnassa yleisimmät kysymykset liittyvät yhteisten tilojen valvontaan, sisäänkäyntien turvaamiseen, GDPR-vaatimuksiin, keskitettyyn hallintaan ja asukkaiden yksityisyyteen. Palveluasumisessa järjestelmä palvelee sekä turvallisuutta että resurssien hallintaa.',
        'ctaOtsikko': 'Tarvitsetko palveluasumisen ratkaisun?',
        'ctaTeksti': 'Saat ehdotuksen, joka sopii palveluasumisen toimintaympäristöön.',
        'ctaPainike': 'Pyydä kartoitus',
    },
    'teollisuuteen': {
        'aiVastaus': 'Teollisuuden kameravalvonnassa yleisimmät kysymykset koskevat tuotantoalueiden valvontaa, työturvallisuutta, PPE-analytiikkaa, ajoneuvojen hallintaa ja GDPR-vaatimuksia teollisessa ympäristössä. Oikein kohdistettu järjestelmä parantaa turvallisuutta ja tuo jäljitettävyyttä prosesseihin.',
        'ctaOtsikko': 'Kysyttävää teollisuuden kameravalvonnasta?',
        'ctaTeksti': 'Saat arvion, joka huomioi teollisuusympäristön vaatimukset.',
        'ctaPainike': 'Pyydä teollisuuskartoitus',
    },
    'logistiikkaan-ja-varastoihin': {
        'aiVastaus': 'Logistiikan kameravalvonnassa yleisimmät kysymykset koskevat lastaus- ja purkualueiden valvontaa, reklamaatioiden todentamista, AI-poikkeamien tunnistusta ja kuljetuskaluston hallintaa. Logistiikassa kameravalvonta tuo jäljitettävyyttä ja nopeuttaa poikkeamien selvitystä.',
        'ctaOtsikko': 'Tarvitsetko logistiikan ratkaisun?',
        'ctaTeksti': 'Saat ehdotuksen, joka kattaa varaston, lastauksen ja kuljetuskaluston.',
        'ctaPainike': 'Pyydä logistiikkakartoitus',
    },
    'kriittiseen-infrastruktuuriin': {
        'aiVastaus': 'Kriittisen infrastruktuurin kameravalvonnassa yleisimmät kysymykset koskevat fyysistä turvallisuutta, audit trail -vaatimuksia, tietoturvaa ja viranomaisvaatimuksia. Kriittisessä infrastruktuurissa kameravalvonta on osa laajempaa varautumisen ja sääntelyn kehystä.',
        'ctaOtsikko': 'Kysyttävää kriittisen infrastruktuurin valvonnasta?',
        'ctaTeksti': 'Saat arvion, joka huomioi sääntely- ja varautumisvaatimukset.',
        'ctaPainike': 'Pyydä infrakartoitus',
    },
    'satamiin': {
        'aiVastaus': 'Sataman kameravalvonnassa yleisimmät kysymykset koskevat ISPS-vaatimuksia, ajoneuvo- ja konttiliikenteen seurantaa, jäljitettävyyttä ja viranomaisyhteistyötä. Satamassa kameravalvonta on sekä turvallisuustyökalu että sääntelyn edellyttämä dokumentointiväline.',
        'ctaOtsikko': 'Tarvitsetko satamakohtaisen ratkaisun?',
        'ctaTeksti': 'Saat ehdotuksen, joka vastaa sataman sääntely- ja turvallisuusvaatimuksiin.',
        'ctaPainike': 'Pyydä satamakartoitus',
    },
    'aluevalvontaan-ja-ulkotiloihin': {
        'aiVastaus': 'Aluevalvonnan yleisimmät kysymykset koskevat piha-alueiden ja aidattujen alueiden valvontaa, ajoneuvoseurantaa, AI-liiketunnistusta ja ulkotilojen GDPR-vaatimuksia. Aluevalvonnassa oikea kamerasijoittelu ja analytiikka vähentävät turhia hälytyksiä.',
        'ctaOtsikko': 'Tarvitsetko aluevalvonnan ratkaisun?',
        'ctaTeksti': 'Saat ehdotuksen ulkotilojen valvonnasta ja sen toteutuksesta.',
        'ctaPainike': 'Pyydä aluevalvontakartoitus',
    },
    'palotorjunta-lampokameroilla': {
        'aiVastaus': 'Palotorjunnan lämpökamerakysymykset koskevat varhaista palon havaitsemista, teollisuus- ja varastokäyttöä, hälytysintegraatioita ja vastuukysymyksiä. Lämpökamerat eivät korvaa palohälytintä, mutta ne havaitsevat lämpöpoikkeaman aikaisemmin kuin perinteinen savuilmaisin.',
        'ctaOtsikko': 'Kysyttävää palotorjunnasta lämpökameroilla?',
        'ctaTeksti': 'Saat arvion siitä, sopiiko lämpökameravalvonta kohteesi palontorjuntaan.',
        'ctaPainike': 'Pyydä lämpökamera-arvio',
    },
    'kiertotalouden-yleiskohteet': {
        'aiVastaus': 'Kiertotalouden kameravalvonnassa yleisimmät kysymykset koskevat materiaalivirtojen seurantaa, ilkivallan ehkäisyä, AI-poikkeamahälytyksiä ja julkisten ympäristöjen GDPR-vaatimuksia. Kiertotalouskohteissa kameravalvonta tukee sekä operatiivista hallintaa että väärinkäytön ehkäisyä.',
        'ctaOtsikko': 'Tarvitsetko kiertotalouden ratkaisun?',
        'ctaTeksti': 'Saat ehdotuksen, joka sopii kiertotalouden toimintaympäristöön.',
        'ctaPainike': 'Pyydä kartoitus',
    },
    'kylmaasemat-ja-itsepalvelupisteet': {
        'aiVastaus': 'Kylmäasemien ja itsepalvelupisteiden kameravalvonnassa yleisimmät kysymykset koskevat miehittämättömien kohteiden turvaa, yöaikaista toimintaa, väärinkäytösten ehkäisyä ja automaatioiden hyödyntämistä. Itsepalvelukohteissa kameravalvonta on usein ainoa silmäpari paikan päällä.',
        'ctaOtsikko': 'Kysyttävää itsepalvelukohteen valvonnasta?',
        'ctaTeksti': 'Saat ehdotuksen miehittämättömän kohteen valvontaratkaisusta.',
        'ctaPainike': 'Pyydä itsepalvelukartoitus',
    },
    'itsepalvelymyymalat-24-7': {
        'aiVastaus': 'Itsepalvelumyymälöiden kameravalvonnassa yleisimmät kysymykset koskevat sisäänkäyntien ja maksujen valvontaa, AI-väärinkäytösten tunnistusta, yksityisyyttä ja ketjumallien hallintaa. Ilman henkilökuntaa toimivissa myymälöissä kameravalvonta on keskeinen osa luottamuksen ja turvallisuuden rakentamista.',
        'ctaOtsikko': 'Tarvitsetko 24/7-myymäläratkaisun?',
        'ctaTeksti': 'Saat ehdotuksen, joka sopii miehittämättömän myymälän tarpeisiin.',
        'ctaPainike': 'Pyydä myymäläkartoitus',
    },
}


def update_faq_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split front matter and body
    parts = content.split('---', 2)
    if len(parts) < 3:
        print(f'SKIP {filepath}: no valid front matter')
        return False

    fm = yaml.safe_load(parts[1])
    body = parts[2]

    slug = fm.get('slug', '')
    needs_update = False

    # Check if aiVastaus is empty
    if not fm.get('aiVastaus'):
        # Find matching supplement
        for key, supplement in FAQ_SUPPLEMENTS.items():
            if key in slug:
                fm['aiVastaus'] = supplement['aiVastaus']
                fm['ctaOtsikko'] = supplement['ctaOtsikko']
                fm['ctaTeksti'] = supplement['ctaTeksti']
                fm['ctaPainike'] = supplement['ctaPainike']
                needs_update = True
                break

    if not needs_update:
        # Also check if CTA is still default
        if fm.get('ctaOtsikko') == 'Pyydä kartoitus' and fm.get('ctaTeksti') == 'Ota yhteyttä ja saat räätälöidyn ehdotuksen.':
            for key, supplement in FAQ_SUPPLEMENTS.items():
                if key in slug:
                    fm['ctaOtsikko'] = supplement['ctaOtsikko']
                    fm['ctaTeksti'] = supplement['ctaTeksti']
                    fm['ctaPainike'] = supplement['ctaPainike']
                    needs_update = True
                    break

    if needs_update:
        yaml_fm = yaml.dump(fm, allow_unicode=True, default_flow_style=False, sort_keys=False)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write('---\n')
            f.write(yaml_fm)
            f.write('---')
            f.write(body)
        return True
    return False


# Find all FAQ files
faq_files = glob.glob(os.path.join(base, '**/*faq.md'), recursive=True)
updated = 0
for fpath in sorted(faq_files):
    result = update_faq_file(fpath)
    status = 'UPDATED' if result else 'OK (no change needed)'
    fname = os.path.basename(fpath)
    print(f'{status}: {fname}')
    if result:
        updated += 1

print(f'\nDone! {updated} FAQ pages updated out of {len(faq_files)} total.')
