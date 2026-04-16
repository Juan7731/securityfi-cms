#!/usr/bin/env python3
"""
Fix meta-level issues found by audit-meta.py.
- H1 === metaTitle: add differentiating modifier to metaTitle
- Too-long metaDescriptions: trim to under 155 chars
- Too-long metaTitles: shorten to under 65 chars
- Duplicate aiVastaus: differentiate
"""

import os
import re
import sys
import yaml
from pathlib import Path

CONTENT_DIR = Path(__file__).resolve().parent.parent / "src" / "content" / "sivut"


def read_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def write_file(filepath, content):
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def extract_frontmatter_raw(content):
    """Extract frontmatter as raw text and return (frontmatter_text, body)."""
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)", content, re.DOTALL)
    if not match:
        return None, content
    return match.group(1), match.group(2)


def replace_field(fm_text, field, old_value, new_value):
    """Replace a YAML field value in frontmatter text, handling multiline YAML strings."""
    # Try single-line replacement first
    # Pattern: field: value or field: "value"
    old_escaped = re.escape(old_value)

    # For multiline YAML values, we need to reconstruct the field
    lines = fm_text.split('\n')
    result_lines = []
    i = 0
    found = False
    while i < len(lines):
        line = lines[i]
        # Check if this line starts with the field
        if line.startswith(f"{field}:") and not found:
            # Collect the full value (may be multiline)
            full_value_lines = [line]
            j = i + 1
            while j < len(lines):
                next_line = lines[j]
                # If next line is indented (continuation), include it
                if next_line.startswith('  ') and not re.match(r'^[a-zA-Z]', next_line):
                    full_value_lines.append(next_line)
                    j += 1
                else:
                    break

            # Reconstruct the full value to check if it matches
            full_text = '\n'.join(full_value_lines)
            # Extract the value part
            value_match = re.match(rf"^{field}:\s*(.*)", full_text, re.DOTALL)
            if value_match:
                extracted = value_match.group(1).strip()
                # Remove YAML multiline formatting
                extracted_clean = re.sub(r'\s+', ' ', extracted).strip()
                old_clean = re.sub(r'\s+', ' ', old_value).strip()

                if extracted_clean == old_clean:
                    # Replace with new value
                    if len(new_value) > 70:
                        # Use YAML multiline folded style
                        result_lines.append(f"{field}: >-")
                        # Word-wrap at ~76 chars
                        words = new_value.split()
                        current_line = "  "
                        for word in words:
                            if len(current_line) + len(word) + 1 > 78:
                                result_lines.append(current_line)
                                current_line = "  " + word
                            else:
                                if current_line == "  ":
                                    current_line += word
                                else:
                                    current_line += " " + word
                        if current_line.strip():
                            result_lines.append(current_line)
                    else:
                        result_lines.append(f"{field}: {new_value}")
                    found = True
                    i = j
                    continue

            # If no match, keep original
            for vl in full_value_lines:
                result_lines.append(vl)
            i = j
            continue

        result_lines.append(line)
        i += 1

    if found:
        return '\n'.join(result_lines)
    return fm_text


def update_frontmatter_field(filepath, field, old_value, new_value):
    """Update a specific frontmatter field in a file."""
    content = read_file(filepath)
    fm_text, body = extract_frontmatter_raw(content)
    if fm_text is None:
        return False

    new_fm = replace_field(fm_text, field, old_value, new_value)
    if new_fm == fm_text:
        return False

    new_content = f"---\n{new_fm}\n---\n{body}"
    write_file(filepath, new_content)
    return True


def main():
    changes = []

    # ================================================================
    # FIX 1: H1 === metaTitle - differentiate metaTitle
    # Also handles metaTitle length (>65 chars) at the same time
    # ================================================================

    # Map of file -> new metaTitle (must differ from H1 AND be <=65 chars)
    meta_title_fixes = {
        # SILO 1
        "silo-1/apteekkeihin--asiakas-ja-myyntialueet.md": "Apteekin myyntialueiden valvonta – opas",
        "silo-1/apteekkeihin--laki-gdpr.md": "Apteekin kameravalvonta ja GDPR – opas",
        "silo-1/apteekkeihin--uhka-ja-hairiotilanteet.md": "Uhkatilanteiden todentaminen apteekissa – opas",
        "silo-1/apteekkeihin--liiketoimintadata-analytiikka.md": "Apteekin kameravalvonnan analytiikka – opas",
        "silo-1/apteekkeihin.md": "Kameravalvonta apteekkeihin – turvaa henkilöstö",
        "silo-1/hoivakodeille--faq.md": "Hoivakodin kameravalvonta – FAQ",
        "silo-1/hoivakodeille--hatakutsupainikkeet-ja-video.md": "Hätäkutsupainikkeet ja video hoivakodissa – opas",
        "silo-1/hoivakodeille--keskitetty-hallinta-ketjuille.md": "Hoivakotiketjun keskitetty hallinta – opas",
        "silo-1/hoivakodeille--laaketurvallisuuden-dokumentointi.md": "Lääketurvallisuuden dokumentointi – opas",
        "silo-1/hoivakodeille--laki-gdpr-ja-yksilonsuoja.md": "Hoivakodin GDPR ja yksilönsuoja – opas",
        "silo-1/hoivakodeille--ulkoalueet-ja-turvallinen-liikkuminen.md": "Hoivakodin ulkoalueet ja liikkuminen – opas",
        "silo-1/hoivakodeille--etakaytto.md": "Hoivakodin kameroiden etäkäyttö – opas",
        "silo-1/hoivakodeille.md": "Kameravalvonta hoivakodeille – turvaa arki",
        "silo-1/liiketoimintadata-analytiikka.md": "Kameravalvonnan liiketoimintadata – opas",
        "silo-1/maatiloille-ja-maatalouteen--etavalvonta-ja-halytykset.md": "Maatilan etävalvonta ja hälytykset – opas",
        "silo-1/maatiloille-ja-maatalouteen--faq.md": "Maatilan kameravalvonta – FAQ",
        "silo-1/maatiloille-ja-maatalouteen--ilkivalta-ja-varkaudet.md": "Maatilan ilkivalta ja varkaudet – ehkäisy",
        "silo-1/maatiloille-ja-maatalouteen--piha-alueet-ja-koneet.md": "Maatilan piha-alueet ja koneet – valvonta",
        "silo-1/maatiloille-ja-maatalouteen--rakennukset-ja-varastot.md": "Maatilan rakennusten ja varastojen valvonta",
        "silo-1/maatiloille-ja-maatalouteen--etakaytto.md": "Maatilan kameroiden etäkäyttö – opas",
        "silo-1/maatiloille-ja-maatalouteen--liiketoimintadata-analytiikka.md": "Maatilan kameravalvonnan data – opas",
        "silo-1/maatiloille-ja-maatalouteen.md": "Kameravalvonta maatiloille – suojaa tila",
        "silo-1/myymalan-kameravalvonta--faq.md": "Myymälän kameravalvonta – FAQ",
        "silo-1/myymalan-laki-ja-henkilosto.md": "Myymälän kameravalvonta ja laki – opas",
        "silo-1/myymalan-myymalavarkaudet-ja-havikki.md": "Myymälävarkaudet ja hävikin ehkäisy – opas",
        "silo-1/myymalan-ai-myymalassa.md": "AI myymälässä – poikkeamien tunnistus",
        "silo-1/myymalan-hinta.md": "Myymälän kameravalvonnan hinta – vertailu",
        "silo-1/myymalan-etakaytto.md": "Myymälän kameroiden etäkäyttö – opas",
        "silo-1/myymalan-liiketoimintadata-analytiikka.md": "Myymälän kameradatan analytiikka – opas",
        "silo-1/oppilaitoksiin-ja-kouluihin--hairiotilanteiden-todentaminen.md": "Häiriötilanteiden todentaminen koulussa",
        "silo-1/oppilaitoksiin-ja-kouluihin--kouluturvallisuus.md": "Kouluturvallisuus ja kameravalvonta – opas",
        "silo-1/oppilaitoksiin-ja-kouluihin--kuvaaminen-ja-gdpr.md": "Kuvaaminen koulussa ja GDPR – opas",
        "silo-1/oppilaitoksiin-ja-kouluihin--pihat-sisaankaynnit-ja-kaytavat.md": "Koulun pihat ja sisäänkäynnit – valvonta",
        "silo-1/oppilaitoksiin-ja-kouluihin--reaaliaikaiset-halytykset.md": "Reaaliaikaiset hälytykset koulussa – opas",
        "silo-1/oppilaitoksiin-ja-kouluihin--sisaympariston-hyvinvoinnin-seuranta.md": "Oppilaitoksen olosuhdeseuranta – opas",
        "silo-1/oppilaitoksiin-ja-kouluihin--tietosuojayhteensopiva-ennaltaehkaisy.md": "Tietosuojayhteensopiva ennaltaehkäisy koulussa",
        "silo-1/oppilaitoksiin-ja-kouluihin.md": "Kameravalvonta kouluihin – turvaa oppilaat",
        "silo-1/oppilaitoksiin-ja-kouluihin--etakaytto.md": "Oppilaitoksen kameroiden etäkäyttö – opas",
        "silo-1/oppilaitoksiin-ja-kouluihin--faq.md": "Oppilaitoksen kameravalvonta – FAQ",
        "silo-1/oppilaitoksiin-ja-kouluihin--liiketoimintadata-analytiikka.md": "Oppilaitoksen kameradatan analytiikka – opas",
        "silo-1/oppilaitoksiin-ja-kouluihin--hoyry-ja-aerosolihavainnointi.md": "Höyry- ja aerosolihavainnointi koulussa",
        "silo-1/palveluasumiseen--faq.md": "Palveluasumisen kameravalvonta – FAQ",
        "silo-1/palveluasumiseen--keskitetty-hallinta.md": "Palveluasumisen keskitetty hallinta – opas",
        "silo-1/palveluasumiseen--laki-gdpr-palveluasumisessa.md": "GDPR palveluasumisessa – opas",
        "silo-1/palveluasumiseen--sisaankaynnit-ja-ulkoalueet.md": "Palveluasumisen sisäänkäynnit – valvonta",
        "silo-1/palveluasumiseen--tilannekuva-analyysit-ja-raportit.md": "Palveluasumisen tilannekuva ja analyysit",
        "silo-1/palveluasumiseen--yhteiset-tilat-ja-kulkureitit.md": "Palveluasumisen yhteiset tilat – valvonta",
        "silo-1/palveluasumiseen--etakaytto.md": "Palveluasumisen kameroiden etäkäyttö – opas",
        "silo-1/palveluasumiseen--liiketoimintadata-analytiikka.md": "Palveluasumisen analytiikka – opas",
        "silo-1/palveluasumiseen.md": "Kameravalvonta palveluasumiseen – turvaa arki",
        "silo-1/pienyrityksille--edulliset-ratkaisut.md": "Edullinen kameravalvonta pienyrityksille",
        "silo-1/pienyrityksille--hinta-ja-kayttoonotto.md": "Pienyrityksen kameravalvonnan hinta – opas",
        "silo-1/pienyrityksille--etakaytto.md": "Pienyrityksen kameroiden etäkäyttö – opas",
        "silo-1/pienyrityksille--etakaytto-ilman-it-osaamista.md": "Etäkäyttö ilman IT-osaamista – opas",
        "silo-1/pienyrityksille--laki-gdpr.md": "Pienyrityksen kameravalvonta ja GDPR – opas",
        "silo-1/pienyrityksille--liiketoimintadata-analytiikka.md": "Pienyrityksen kameradata – analytiikka",
        "silo-1/pienyrityksille.md": "Kameravalvonta pienyrityksille – helppo alku",
        "silo-1/ravintoloihin--analytiikka-ravintolaymparistossa.md": "Ravintolan analytiikka – kameradata käyttöön",
        "silo-1/ravintoloihin--faq.md": "Ravintolan kameravalvonta – FAQ",
        "silo-1/ravintoloihin--jarjestyksenvalvonnan-tuki.md": "Järjestyksenvalvonnan tuki ravintolassa",
        "silo-1/ravintoloihin--kassojen-ja-myynnin-valvonta.md": "Ravintolan kassojen ja myynnin valvonta",
        "silo-1/ravintoloihin--laki-ja-henkilosto.md": "Ravintolan kameravalvonta ja laki – opas",
        "silo-1/ravintoloihin--varaston-ja-taka-alueiden-valvonta.md": "Ravintolan varasto ja taka-alueet – valvonta",
        "silo-1/ravintoloihin--liiketoimintadata-analytiikka.md": "Ravintolan kameradatan analytiikka – opas",
        "silo-1/ravintoloihin.md": "Kameravalvonta ravintoloihin – turvaa toiminta",
        "silo-1/yritykselle--jarjestelma.md": "Yrityksen kameravalvontajärjestelmä – opas",
        "silo-1/yritykselle--kayttotarkoitukset.md": "Kameravalvonnan käyttötarkoitukset – opas",
        "silo-1/yritykselle--laki-gdpr.md": "Yrityksen kameravalvonta ja GDPR – opas",
        "silo-1/yritykselle--liiketoimintadata-analytiikka.md": "Yrityksen kameradatan analytiikka – opas",
        "silo-1/yritykselle.md": "Kameravalvonta yritykselle – turvaa toiminta",
        "silo-1/kameravalvonta.md": "Kameravalvonta – ratkaisut eri toimialoille",
        "silo-1/etakaytto.md": "Kameravalvonnan etäkäyttö – opas",

        # SILO 2
        "silo-2/aluevalvontaan-ja-ulkotiloihin--ai-liiketunnistus-ja-rajaukset.md": "AI-liiketunnistus ulkovalvonnassa – opas",
        "silo-2/aluevalvontaan-ja-ulkotiloihin--faq.md": "Aluevalvonnan kameravalvonta – FAQ",
        "silo-2/aluevalvontaan-ja-ulkotiloihin--informointi-ja-gdpr-ulkotiloissa.md": "GDPR ja informointi ulkotiloissa – opas",
        "silo-2/aluevalvontaan-ja-ulkotiloihin--kulkureitit-ja-ajoneuvoliikenne.md": "Kulkureittien ja ajoneuvoliikenteen valvonta",
        "silo-2/aluevalvontaan-ja-ulkotiloihin--piha-alueet-ja-aidatut-alueet.md": "Piha-alueiden ja aidattujen alueiden valvonta",
        "silo-2/aluevalvontaan-ja-ulkotiloihin.md": "Kameravalvonta ulkotiloihin – aluevalvonta",
        "silo-2/aluevalvontaan-ja-ulkotiloihin--liiketoimintadata-analytiikka.md": "Aluevalvonnan analytiikka – opas",
        "silo-2/itsepalvelymyymalat-24-7--ai-vaarinkaytosten-tunnistus.md": "AI-väärinkäytösten tunnistus – myymälät 24/7",
        "silo-2/itsepalvelymyymalat-24-7--sisaankaynnit-ja-maksut.md": "Sisäänkäynnit ja maksut – myymälät 24/7",
        "silo-2/itsepalvelymyymalat-24-7--etakaytto.md": "Itsepalvelumyymälän kameroiden etähallinta",
        "silo-2/itsepalvelymyymalat-24-7--liiketoimintadata-analytiikka.md": "Itsepalvelumyymälän analytiikka – opas",
        "silo-2/kierratyspisteet-ja-lajitteluasemat--etakaytto.md": "Kierrätyspisteen kameroiden etäkäyttö – opas",
        "silo-2/kierratyspisteet-ja-lajitteluasemat--gdpr.md": "GDPR kierrätyspisteillä – tietosuojaopas",
        "silo-2/kierratyspisteet-ja-lajitteluasemat--luvaton-dumppaus.md": "Luvattoman dumppauksen ehkäisy – opas",
        "silo-2/kierratyspisteet-ja-lajitteluasemat--viranomaisyhteistyo.md": "Viranomaisyhteistyö kierrätyspisteillä – opas",
        "silo-2/kierratyspisteet-ja-lajitteluasemat--esite-paattajille.md": "Kierrätyspisteiden valvonta – päättäjän opas",
        "silo-2/kierratyspisteet-ja-lajitteluasemat--liiketoimintadata-analytiikka.md": "Kierrätyspisteiden analytiikka – opas",
        "silo-2/kiertotalouden-yleiskohteet--ai-poikkeamahalytykset.md": "AI-poikkeamahälytykset kiertotalouskohteissa",
        "silo-2/kiertotalouden-yleiskohteet--faq.md": "Kiertotalouskohteiden kameravalvonta – FAQ",
        "silo-2/kiertotalouden-yleiskohteet--gdpr-julkisessa-ymparistossa.md": "GDPR kiertotalouskohteissa – opas",
        "silo-2/kiertotalouden-yleiskohteet--ilkivalta-ja-vaarinkaytto.md": "Ilkivalta kiertotalouskohteissa – ehkäisy",
        "silo-2/kiertotalouden-yleiskohteet--materiaalivirrat.md": "Materiaalivirtojen valvonta – opas",
        "silo-2/kiertotalouden-yleiskohteet--etakaytto.md": "Kiertotalouskohteiden kameroiden etäkäyttö",
        "silo-2/kiertotalouden-yleiskohteet--liiketoimintadata-analytiikka.md": "Kiertotalouden kameradata – analytiikka",
        "silo-2/kiertotalouden-yleiskohteet.md": "Kameravalvonta kiertotalouskohteisiin – opas",
        "silo-2/kriittiseen-infrastruktuuriin--audit-trail-ja-lokitus.md": "Audit trail ja lokitus – kriittinen infra",
        "silo-2/kriittiseen-infrastruktuuriin--faq.md": "Kriittisen infrastruktuurin valvonta – FAQ",
        "silo-2/kriittiseen-infrastruktuuriin--fyysinen-turvallisuus-ja-varautuminen.md": "Fyysinen turvallisuus kriittisessä infrassa",
        "silo-2/kriittiseen-infrastruktuuriin--saantely-ja-viranomaisvaatimukset.md": "Viranomaisvaatimukset kriittisessä infrassa",
        "silo-2/kriittiseen-infrastruktuuriin--tietoturva-ja-verkkoarkkitehtuuri.md": "Tietoturva kriittisessä infrastruktuurissa",
        "silo-2/kriittiseen-infrastruktuuriin--etakaytto.md": "Kriittisen infran kameroiden etähallinta",
        "silo-2/kriittiseen-infrastruktuuriin--liiketoimintadata-analytiikka.md": "Kriittisen infran analytiikka – opas",
        "silo-2/kriittiseen-infrastruktuuriin.md": "Kameravalvonta kriittiseen infrastruktuuriin",
        "silo-2/kylmaasemat-ja-itsepalvelupisteet--automaatiot.md": "Kylmäaseman automaatiot – kameravalvonta",
        "silo-2/kylmaasemat-ja-itsepalvelupisteet--faq.md": "Kylmäasemien kameravalvonta – FAQ",
        "silo-2/kylmaasemat-ja-itsepalvelupisteet--miehittamattomat-kohteet.md": "Miehittämättömien kohteiden valvonta – opas",
        "silo-2/kylmaasemat-ja-itsepalvelupisteet--vaarinkaytto.md": "Väärinkäytön ehkäisy kylmäasemilla – opas",
        "silo-2/kylmaasemat-ja-itsepalvelupisteet--yoaikainen-toiminta.md": "Yöaikainen toiminta kylmäasemilla – opas",
        "silo-2/kylmaasemat-ja-itsepalvelupisteet--liiketoimintadata-analytiikka.md": "Kylmäaseman kameradata – analytiikka",
        "silo-2/kylmaasemat-ja-itsepalvelupisteet.md": "Kameravalvonta kylmäasemille – 24/7 näkyvyys",
        "silo-2/logistiikkaan-ja-varastoihin--ai-poikkeamien-tunnistus.md": "AI-poikkeamien tunnistus logistiikassa – opas",
        "silo-2/logistiikkaan-ja-varastoihin--ajoneuvojen-ja-kuljetuskaluston-hallinta.md": "Ajoneuvojen hallinta logistiikassa – opas",
        "silo-2/logistiikkaan-ja-varastoihin--faq.md": "Logistiikan kameravalvonta – FAQ",
        "silo-2/logistiikkaan-ja-varastoihin--lastaus-ja-purkualueet.md": "Lastaus- ja purkualueiden valvonta – opas",
        "silo-2/logistiikkaan-ja-varastoihin--reklamaatiot-ja-tapahtumien-todentaminen.md": "Reklamaatioiden todentaminen logistiikassa",
        "silo-2/logistiikkaan-ja-varastoihin--tietosuoja-logistiikkaymparistossa.md": "Tietosuoja logistiikassa – opas",
        "silo-2/logistiikkaan-ja-varastoihin--etakaytto.md": "Logistiikan kameroiden etähallinta – opas",
        "silo-2/logistiikkaan-ja-varastoihin--liiketoimintadata-analytiikka.md": "Logistiikan kameradatan analytiikka – opas",
        "silo-2/logistiikkaan-ja-varastoihin.md": "Kameravalvonta logistiikkaan ja varastoihin",
        "silo-2/palotorjunta-lampokameroilla--faq.md": "Lämpökamerat palotorjunnassa – FAQ",
        "silo-2/palotorjunta-lampokameroilla--integraatiot-halytyksiin.md": "Lämpökamerat ja hälytysintegraatiot – opas",
        "silo-2/palotorjunta-lampokameroilla--teollisuus-ja-varastot.md": "Lämpökamerat teollisuudessa – palotorjunta",
        "silo-2/palotorjunta-lampokameroilla--varhainen-palon-havaitseminen.md": "Varhainen palon havaitseminen – opas",
        "silo-2/palotorjunta-lampokameroilla--vastuut-ja-dokumentointi.md": "Palotorjunnan vastuut ja dokumentointi – opas",
        "silo-2/palotorjunta-lampokameroilla--etakaytto.md": "Lämpökameravalvonnan etähallinta – opas",
        "silo-2/palotorjunta-lampokameroilla--liiketoimintadata-analytiikka.md": "Lämpökameradatan analytiikka – opas",
        "silo-2/palotorjunta-lampokameroilla.md": "Palotorjunta lämpökameroilla – havaitseminen",
        "silo-2/satamiin--ajoneuvo-ja-konttiliikenne.md": "Ajoneuvo- ja konttiliikenteen valvonta satamassa",
        "silo-2/satamiin--isps-alueiden-valvonta.md": "ISPS-alueiden valvonta satamassa – opas",
        "silo-2/satamiin--jaljitettavyys-ja-dokumentointi.md": "Jäljitettävyys satamassa – kameravalvonta",
        "silo-2/satamiin--viranomaisvaatimukset.md": "Sataman viranomaisvaatimukset – opas",
        "silo-2/satamiin--liiketoimintadata-analytiikka.md": "Sataman kameradatan analytiikka – opas",
        "silo-2/satamiin.md": "Kameravalvonta satamiin – ISPS ja logistiikka",
        "silo-2/teollisuuteen--ajoneuvojen-ja-kaluston-hallinta.md": "Teollisuuden ajoneuvo- ja kalustohallinta",
        "silo-2/teollisuuteen--faq.md": "Teollisuuden kameravalvonta – FAQ",
        "silo-2/teollisuuteen--riskialueiden-rajattu-valvonta.md": "Riskialueiden rajattu valvonta – opas",
        "silo-2/teollisuuteen--teollisuuden-gdpr-ja-tyoelama.md": "Teollisuuden GDPR ja työelämä – opas",
        "silo-2/teollisuuteen--tuotantoalueiden-valvonta.md": "Tuotantoalueiden valvonta – opas",
        "silo-2/teollisuuteen--tyoturvallisuus-ja-ppe-analytiikka.md": "Työturvallisuus ja PPE-analytiikka – opas",
        "silo-2/teollisuuteen--perimetri-ja-aluevalvonta.md": "Teollisuuden perimetri ja aluevalvonta",
        "silo-2/teollisuuteen--etakaytto.md": "Teollisuuden kameroiden etäkäyttö – opas",
        "silo-2/teollisuuteen--liiketoimintadata-analytiikka.md": "Teollisuuden kameradatan analytiikka – opas",
        "silo-2/teollisuuteen.md": "Kameravalvonta teollisuuteen – turvaa tuotanto",
        "silo-2/vaativat-ymparistot--etakaytto.md": "Vaativien kohteiden kameroiden etähallinta",
        "silo-2/vaativat-ymparistot--liiketoimintadata-analytiikka.md": "Vaativien kohteiden analytiikka – opas",
        "silo-2/vaativat-ymparistot.md": "Kameravalvonta vaativiin ympäristöihin – opas",

        # SILO 3
        "silo-3/vsaas-kameravalvonta-palveluna.md": "VSaaS – kameravalvonta palveluna – opas",
        "silo-3/etahallinta-ilman-avoimia-portteja.md": "Etähallinta ilman avoimia portteja – opas",
        "silo-3/henkiloturvakamerat-ppe-pte.md": "Henkilöturvakamerat – PPE/PTE-valvonta",
        "silo-3/kasvojentunnistus.md": "Kasvojentunnistus kameravalvonnassa – opas",
        "silo-3/pilvi-ja-hybridi.md": "Pilvi ja hybridi kameravalvonnassa – vertailu",
        "silo-3/teknologia--faq.md": "Kameravalvontateknologia – FAQ",
        "silo-3/teknologia.md": "Kameravalvonnan teknologia – kokonaisopas",
        "silo-3/videoanalytiikka.md": "Videoanalytiikka – tunnistus ja havainnot",

        # SILO 4
        "silo-4/dpia-ja-riskienarviointi.md": "DPIA ja riskienarviointi – kameravalvontaopas",
        "silo-4/gdpr--faq.md": "Kameravalvonta ja GDPR – FAQ",
        "silo-4/rekisteroidyn-oikeudet.md": "Rekisteröidyn oikeudet kameravalvonnassa",
        "silo-4/informointi-ja-kyltit.md": "Kameravalvonnan informointi ja kyltit – opas",
        "silo-4/oikeutettu-etu.md": "Oikeutettu etu kameravalvonnassa – opas",

        # SILO 5
        "silo-5/paikkakunnat--faq.md": "Kameravalvonta paikkakunnittain – FAQ",
        "silo-5/helsinki.md": "Kameravalvonta Helsinki – yritysratkaisut",
        "silo-5/tampere.md": "Kameravalvonta Tampere – yritysratkaisut",
        "silo-5/turku.md": "Kameravalvonta Turku – yritysratkaisut",
        "silo-5/varsinais-suomi.md": "Kameravalvonta Varsinais-Suomi – ratkaisut",

        # SILO 6
        "silo-6/leasing-ja-palvelumallit.md": "Kameravalvonnan leasing ja palvelumallit",
        "silo-6/kameravalvonnan-paivittaminen.md": "Kameravalvonnan päivittäminen – opas",
        "silo-6/lisapalvelut-omiin-kameroihin.md": "Lisäpalvelut omiin kameroihin – opas",
        "silo-6/tallennuskapasiteetin-laajennus.md": "Tallennuskapasiteetin laajennus – opas",
    }

    for rel_path, new_title in meta_title_fixes.items():
        filepath = CONTENT_DIR / rel_path.replace("/", os.sep)
        if not filepath.exists():
            print(f"  WARNING: File not found: {rel_path}")
            continue

        content = read_file(filepath)
        fm_text, body = extract_frontmatter_raw(content)
        if fm_text is None:
            continue

        # Parse to get old value
        try:
            fm = yaml.safe_load(fm_text)
        except:
            continue

        old_title = (fm.get("metaTitle") or "").strip()
        if not old_title:
            continue

        if len(new_title) > 65:
            print(f"  WARNING: New title still too long ({len(new_title)} chars): {new_title}")
            continue

        new_fm = replace_field(fm_text, "metaTitle", old_title, new_title)
        if new_fm != fm_text:
            new_content = f"---\n{new_fm}\n---\n{body}"
            write_file(filepath, new_content)
            changes.append(f"metaTitle: {rel_path}: '{old_title}' -> '{new_title}'")

    # ================================================================
    # FIX 2: Too-long metaDescriptions (>160 chars) - trim to <155
    # ================================================================
    meta_desc_fixes = {
        "silo-1/kameravalvonta.md": "Kameravalvonta suojaa omaisuutta, henkilöstöä ja toimintaa. Tutustu ratkaisuihin yrityksille, myymälöihin, ravintoloihin ja oppilaitoksiin.",
        "silo-2/itsepalvelymyymalat-24-7--ketjumallit.md": "24/7-itsepalvelumyymälöiden ketjumallissa tarvitaan keskitettyä näkyvyyttä, mutta yksikkökohtaiset roolit ja toimintamallit on pidettävä selkeinä.",
        "silo-3/teknologia.md": "Kameravalvonnan teknologia koostuu kameroista, analytiikasta, tallennuksesta, verkoista ja hallinnasta. Jäsennä kokonaisuus oikein.",
        "silo-4/gdpr.md": "Kameravalvonta on henkilötietojen käsittelyä myös ilman tallennusta. Tämä sivu jäsentää GDPR:n, oikeusperusteet ja käytännön velvoitteet.",
        "silo-4/tallenteiden-luovutus-ja-viranomaispyynnot.md": "Tallenteiden luovutus on oma käsittelytoimensa. Viranomaispyynnöt ja muut kolmannet osapuolet pitää käsitellä erillisellä oikeusperusteella.",
        "silo-6/hinta.md": "Kameravalvonnan hinta muodostuu laitteista, asennuksesta, tallennuksesta, etäkäytöstä, analytiikasta ja ylläpidosta – ei vain kameramäärästä.",
        "silo-6/lisapalvelut-omiin-kameroihin.md": "Olemassa olevaan kamerajärjestelmään voidaan lisätä analytiikkaa, etähallintaa, pilvikerroksia ja käyttöoikeushallintaa ilman täyttä uusimista.",
    }

    for rel_path, new_desc in meta_desc_fixes.items():
        filepath = CONTENT_DIR / rel_path.replace("/", os.sep)
        if not filepath.exists():
            print(f"  WARNING: File not found: {rel_path}")
            continue

        content = read_file(filepath)
        fm_text, body = extract_frontmatter_raw(content)
        if fm_text is None:
            continue

        try:
            fm = yaml.safe_load(fm_text)
        except:
            continue

        old_desc = (fm.get("metaDescription") or "").strip()
        if not old_desc:
            continue

        new_fm = replace_field(fm_text, "metaDescription", old_desc, new_desc)
        if new_fm != fm_text:
            new_content = f"---\n{new_fm}\n---\n{body}"
            write_file(filepath, new_content)
            changes.append(f"metaDescription: {rel_path}: trimmed from {len(old_desc)} to {len(new_desc)} chars")

    # ================================================================
    # FIX 3: Duplicate aiVastaus - differentiate the misspelled file
    # ================================================================
    dup_file = CONTENT_DIR / "silo-2" / "itsepalvelymyymalat-24-7--faq.md"
    if dup_file.exists():
        content = read_file(dup_file)
        fm_text, body = extract_frontmatter_raw(content)
        if fm_text:
            try:
                fm = yaml.safe_load(fm_text)
            except:
                fm = None
            if fm:
                old_ai = (fm.get("aiVastaus") or "").strip()
                new_ai = "Miehittämättömien 24/7-itsepalvelumyymälöiden kameravalvontaa koskevat usein kysymykset käsittelevät kulunhallintaa, maksutapahtumien valvontaa, AI-pohjaista väärinkäytösten tunnistusta, asiakkaiden yksityisyyttä sekä ketjumallien keskitettyä hallintaa."
                new_fm = replace_field(fm_text, "aiVastaus", old_ai, new_ai)
                if new_fm != fm_text:
                    new_content = f"---\n{new_fm}\n---\n{body}"
                    write_file(dup_file, new_content)
                    changes.append(f"aiVastaus: silo-2/itsepalvelymyymalat-24-7--faq.md: differentiated from duplicate")

    # ================================================================
    # Report
    # ================================================================
    print(f"\nTotal changes made: {len(changes)}")
    for c in changes:
        print(f"  {c}")


if __name__ == "__main__":
    main()
