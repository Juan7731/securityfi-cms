"""Fix generic CTAs across all pages in src/content/sivut/.

Replaces the default CTA (ctaOtsikko="Pyydä kartoitus", ctaTeksti="Ota yhteyttä
ja saat räätälöidyn ehdotuksen.", ctaPainike="Pyydä kartoitus") with contextual,
page-specific CTAs based on slug, title, and miniSilo.
"""

import os
import re
import glob

BASE = "D:/000_securityfi-site/src/content/sivut"

# Default generic CTA values to match
DEFAULT_CTA_OTSIKKO = "Pyydä kartoitus"
DEFAULT_CTA_TEKSTI = "Ota yhteyttä ja saat räätälöidyn ehdotuksen."
DEFAULT_CTA_PAINIKE = "Pyydä kartoitus"


def parse_frontmatter(content):
    """Parse YAML frontmatter from markdown content. Returns dict of fields."""
    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return {}
    fm_text = match.group(1)
    result = {}
    for key in ["title", "slug", "miniSilo", "ctaOtsikko", "ctaTeksti", "ctaPainike", "silo"]:
        # Handle multiline YAML values (with indented continuation)
        pattern = rf"^{key}:\s*(.+?)(?:\n(?=\S)|\Z)"
        m = re.search(pattern, fm_text, re.MULTILINE | re.DOTALL)
        if m:
            val = m.group(1).strip()
            # Handle YAML multiline: join continuation lines
            val = re.sub(r"\n\s+", " ", val)
            # Remove surrounding quotes
            val = val.strip("'\"")
            result[key] = val
    return result


def has_default_cta(fields):
    """Check if the page has the exact default generic CTA."""
    return (
        fields.get("ctaOtsikko") == DEFAULT_CTA_OTSIKKO
        and fields.get("ctaTeksti") == DEFAULT_CTA_TEKSTI
    )


def get_industry_name(mini_silo):
    """Map miniSilo slugs to human-readable Finnish industry names."""
    names = {
        "apteekkeihin": "apteekin",
        "hoivakodeille": "hoivakodin",
        "palveluasumiseen": "palveluasumisen",
        "maatiloille-ja-maatalouteen": "maatilan",
        "yritykselle": "yrityksen",
        "pienyrityksille": "pienyrityksen",
        "myymalan-kameravalvonta": "myymälän",
        "myymalan-ai-myymalassa": "myymälän",
        "ravintoloihin": "ravintolan",
        "oppilaitoksiin-ja-kouluihin": "oppilaitoksen",
        "teollisuuteen": "teollisuuden",
        "logistiikkaan-ja-varastoihin": "logistiikan",
        "kriittiseen-infrastruktuuriin": "kriittisen kohteen",
        "satamiin": "sataman",
        "aluevalvontaan-ja-ulkotiloihin": "ulkotilojen",
        "palotorjunta-lampokameroilla": "lämpökameran",
        "kiertotalouden-yleiskohteet": "kiertotalouskohteen",
        "kierratyspisteet-ja-lajitteluasemat": "kierrätyskohteen",
        "kylmaasemat-ja-itsepalvelupisteet": "kylmäaseman",
        "itsepalvelymyymalat-24-7": "24/7-myymälän",
        "vaativat-ymparistot": "vaativan kohteen",
    }
    return names.get(mini_silo, "")


def get_industry_name_partitive(mini_silo):
    """Partitive form for 'Pyydä X kartoitus' type sentences."""
    names = {
        "apteekkeihin": "apteekkiin",
        "hoivakodeille": "hoivakotiin",
        "palveluasumiseen": "palveluasumiseen",
        "maatiloille-ja-maatalouteen": "maatilalle",
        "yritykselle": "yritykselle",
        "pienyrityksille": "pienyritykselle",
        "myymalan-kameravalvonta": "myymälään",
        "ravintoloihin": "ravintolaan",
        "oppilaitoksiin-ja-kouluihin": "oppilaitokseen",
        "teollisuuteen": "teollisuuskohteeseen",
        "logistiikkaan-ja-varastoihin": "logistiikkaan",
        "kriittiseen-infrastruktuuriin": "kriittiseen kohteeseen",
        "satamiin": "satamaan",
        "aluevalvontaan-ja-ulkotiloihin": "ulkotiloihin",
        "palotorjunta-lampokameroilla": "lämpökameravalvontaan",
        "kiertotalouden-yleiskohteet": "kiertotalouskohteeseen",
        "kierratyspisteet-ja-lajitteluasemat": "kierrätyspisteelle",
        "kylmaasemat-ja-itsepalvelupisteet": "kylmäasemalle",
        "itsepalvelymyymalat-24-7": "24/7-myymälään",
        "vaativat-ymparistot": "vaativaan kohteeseen",
    }
    return names.get(mini_silo, "")


def generate_cta(slug, title, mini_silo, silo):
    """Generate contextual CTA based on page context."""
    slug_lower = slug.lower() if slug else ""
    title_lower = title.lower() if title else ""
    industry = get_industry_name(mini_silo)
    industry_illative = get_industry_name_partitive(mini_silo)

    # Determine the sub-topic from slug (last segment after --)
    slug_parts = slug_lower.split("/")
    last_segment = slug_parts[-1] if slug_parts else ""

    # --- RULE 1: Legal / GDPR pages ---
    if "laki" in last_segment or "gdpr" in last_segment or "tietosuoja" in last_segment:
        if industry:
            return {
                "ctaOtsikko": f"Tarkista {industry} tietosuojakäytännöt",
                "ctaTeksti": f"Saat arvion kameravalvonnan GDPR-vaatimuksista ja käytännön toimenpiteistä.",
                "ctaPainike": "Pyydä lakitarkistus",
            }
        return {
            "ctaOtsikko": "Tarkista kameravalvonnan lainmukaisuus",
            "ctaTeksti": "Saat arvion tietosuojavaatimuksista, oikeusperusteista ja käytännön velvoitteista.",
            "ctaPainike": "Pyydä lakitarkistus",
        }

    # --- RULE 2: Price pages ---
    if "hinta" in last_segment or "kustannus" in last_segment:
        return {
            "ctaOtsikko": "Pyydä kameravalvonnan hinta-arvio",
            "ctaTeksti": "Saat erittelyn kustannuksista, joka perustuu todelliseen tarpeeseen eikä laitelistaan.",
            "ctaPainike": "Pyydä hinta-arvio",
        }

    # --- RULE 3: Analytics / data pages ---
    if "analytiikka" in last_segment or "liiketoimintadata" in last_segment or "data" in last_segment:
        if industry:
            otsikko = f"Selvitä {industry} analytiikan hyödyt"
            if len(otsikko) > 50:
                otsikko = f"Selvitä {industry} analytiikka"
            return {
                "ctaOtsikko": otsikko,
                "ctaTeksti": f"Saat ehdotuksen hyödyllisimmistä mittareista ja raporteista kohteellesi.",
                "ctaPainike": "Pyydä analytiikka-arvio",
            }
        return {
            "ctaOtsikko": "Selvitä analytiikan hyödyt kohteessasi",
            "ctaTeksti": "Saat ehdotuksen mittareista, raporteista ja tiedolla johtamisen mallista.",
            "ctaPainike": "Pyydä analytiikka-arvio",
        }

    # --- RULE 4: Remote access pages ---
    if "etakaytto" in last_segment or "etahallinta" in last_segment or "etavalvonta" in last_segment:
        if industry:
            return {
                "ctaOtsikko": f"Suunnittele {industry} etäkäyttöratkaisu",
                "ctaTeksti": "Saat ehdotuksen etäkäytöstä, käyttöoikeuksista ja tietoturvasta.",
                "ctaPainike": "Pyydä etäkäyttöarvio",
            }
        return {
            "ctaOtsikko": "Suunnittele etäkäyttö oikein alusta asti",
            "ctaTeksti": "Saat ehdotuksen etähallinnasta, rooleista ja tietoturvallisesta toteutuksesta.",
            "ctaPainike": "Pyydä etäkäyttöarvio",
        }

    # --- RULE 5: System / technology pages ---
    if "jarjestelma" in last_segment or "teknologia" in last_segment:
        return {
            "ctaOtsikko": "Suunnittele järjestelmäkokonaisuus",
            "ctaTeksti": "Saat ehdotuksen kameroista, tallennuksesta, analytiikasta ja hallinnasta.",
            "ctaPainike": "Pyydä järjestelmäarvio",
        }

    # --- RULE 6: FAQ pages ---
    if "faq" in last_segment:
        if industry:
            return {
                "ctaOtsikko": f"Kysy lisää {industry} ratkaisusta",
                "ctaTeksti": "Vastaamme kysymyksiisi ja autamme löytämään oikean ratkaisun.",
                "ctaPainike": "Ota yhteyttä",
            }
        return {
            "ctaOtsikko": "Eikö vastausta löytynyt?",
            "ctaTeksti": "Ota yhteyttä ja vastaamme juuri sinun tilanteestasi.",
            "ctaPainike": "Kysy asiantuntijalta",
        }

    # --- RULE 7: Location/city pages (silo 5) ---
    if silo == "5":
        city = last_segment.replace("-", " ").title()
        return {
            "ctaOtsikko": f"Pyydä kartoitus – {city}",
            "ctaTeksti": f"Saat paikallisen asiantuntijan ehdotuksen kohteesi kameravalvonnasta.",
            "ctaPainike": "Pyydä kartoitus",
        }

    # --- RULE 8: Service pages (silo 6) ---
    if silo == "6":
        if "huolto" in last_segment or "yllapito" in last_segment or "elinkaari" in last_segment:
            return {
                "ctaOtsikko": "Pyydä huolto- ja ylläpitotarjous",
                "ctaTeksti": "Saat ehdotuksen huolto-ohjelmasta, joka pitää järjestelmän toimintakunnossa.",
                "ctaPainike": "Pyydä huoltotarjous",
            }
        if "paivittaminen" in last_segment or "laajennus" in last_segment:
            return {
                "ctaOtsikko": "Selvitä päivityksen tai laajennuksen tarve",
                "ctaTeksti": "Saat arvion nykyisen järjestelmän tilasta ja järkevimmästä päivityspolusta.",
                "ctaPainike": "Pyydä päivitysarvio",
            }
        if "leasing" in last_segment or "palvelumalli" in last_segment:
            return {
                "ctaOtsikko": "Vertaile hankinta- ja palvelumalleja",
                "ctaTeksti": "Saat selkeän vertailun leasing-, palvelu- ja omistusmallien eroista.",
                "ctaPainike": "Pyydä mallien vertailu",
            }
        if "kartoitus" in last_segment or "kuntotarkastus" in last_segment:
            return {
                "ctaOtsikko": "Tilaa kameravalvonnan kuntotarkastus",
                "ctaTeksti": "Saat selkeän raportin järjestelmän tilasta, puutteista ja suosituksista.",
                "ctaPainike": "Tilaa kuntotarkastus",
            }
        if "lisapalvelut" in last_segment:
            return {
                "ctaOtsikko": "Selvitä lisäpalvelut omiin kameroihisi",
                "ctaTeksti": "Saat ehdotuksen palveluista, joilla saat nykyisestä järjestelmästä enemmän irti.",
                "ctaPainike": "Kysy lisäpalveluista",
            }
        # Generic silo 6 fallback
        return {
            "ctaOtsikko": "Kysy palveluistamme",
            "ctaTeksti": "Saat selkeän ehdotuksen, joka sopii nykyiseen tilanteeseesi.",
            "ctaPainike": "Ota yhteyttä",
        }

    # --- RULE 9: Specific sub-topic pages (contains -- in filename = sub-page) ---
    # Detect sub-pages by checking if slug has 3+ parts
    if len(slug_parts) >= 3 and industry:
        # Specific sub-topic CTAs based on common patterns
        if "halytyk" in last_segment or "automaatio" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} hälytysratkaisu",
                "ctaTeksti": "Saat ehdotuksen hälytyksistä, automaatioista ja reagointimallista.",
                "ctaPainike": "Pyydä hälytysarvio",
            }
        if "ilkivalta" in last_segment or "varkau" in last_segment or "vaarinkayt" in last_segment:
            return {
                "ctaOtsikko": f"Ehkäise {industry} ilkivalta ja hävikit",
                "ctaTeksti": "Saat ehdotuksen valvonnasta, joka ehkäisee vahinkoja ja tukee selvitystyötä.",
                "ctaPainike": "Pyydä turva-arvio",
            }
        if "kulku" in last_segment or "sisaankayn" in last_segment or "portti" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} kulunvalvonta",
                "ctaTeksti": "Saat ehdotuksen sisäänkäyntien, kulkureittien ja alueiden valvonnasta.",
                "ctaPainike": "Pyydä kulkuarvio",
            }
        if "piha" in last_segment or "ulko" in last_segment or "alue" in last_segment or "perimetri" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} aluevalvonta",
                "ctaTeksti": "Saat ehdotuksen ulkotilojen, piha-alueiden ja rajojen kameravalvonnasta.",
                "ctaPainike": "Pyydä aluearvio",
            }
        if "reklamaatio" in last_segment or "todentam" in last_segment or "dokumentoi" in last_segment or "jaljitettav" in last_segment:
            return {
                "ctaOtsikko": f"Paranna {industry} tapahtumien todennettavuus",
                "ctaTeksti": "Saat ehdotuksen ratkaisusta, joka dokumentoi tapahtumat ja nopeuttaa selvityksiä.",
                "ctaPainike": "Pyydä dokumentointiarvio",
            }
        if "hallinta" in last_segment or "ketju" in last_segment or "keskitetty" in last_segment:
            return {
                "ctaOtsikko": f"Rakenna {industry} keskitetty hallinta",
                "ctaTeksti": "Saat ehdotuksen monipaikkaisen valvonnan hallinnasta ja roolien jaosta.",
                "ctaPainike": "Pyydä hallintamalliarvio",
            }
        if "tietoturva" in last_segment or "verkko" in last_segment or "kyber" in last_segment:
            return {
                "ctaOtsikko": f"Varmista {industry} tietoturvaratkaisu",
                "ctaTeksti": "Saat arvion verkon, käyttöoikeuksien ja kyberturvan toteutuksesta.",
                "ctaPainike": "Pyydä tietoturva-arvio",
            }
        if "kaytto" in last_segment and "oikeu" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} käyttöoikeusmalli",
                "ctaTeksti": "Saat ehdotuksen rooleista, oikeuksista ja pääsynhallinnasta.",
                "ctaPainike": "Pyydä käyttöoikeusarvio",
            }
        if "ai" in last_segment or "tunnist" in last_segment or "poikkeama" in last_segment:
            return {
                "ctaOtsikko": f"Selvitä {industry} AI-analytiikan hyödyt",
                "ctaTeksti": "Saat arvion siitä, missä tekoäly tuo todellista lisäarvoa valvontaan.",
                "ctaPainike": "Pyydä AI-arvio",
            }
        if "ajoneuvo" in last_segment or "kalusto" in last_segment or "kontti" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} ajoneuvo- ja kalustovalvonta",
                "ctaTeksti": "Saat ehdotuksen ajoneuvoliikenteen, kaluston ja logistiikan valvonnasta.",
                "ctaPainike": "Pyydä kalustoarvio",
            }
        if "viranomais" in last_segment or "saantely" in last_segment or "isps" in last_segment or "audit" in last_segment:
            return {
                "ctaOtsikko": f"Varmista {industry} viranomaisvaatimukset",
                "ctaTeksti": "Saat arvion sääntelyvaatimuksista ja niiden huomioinnista valvontaratkaisussa.",
                "ctaPainike": "Pyydä vaatimusarvio",
            }
        if "tuotanto" in last_segment or "linja" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} tuotantovalvonta",
                "ctaTeksti": "Saat ehdotuksen tuotantolinjojen, prosessien ja turvallisuuden valvonnasta.",
                "ctaPainike": "Pyydä tuotantoarvio",
            }
        if "riski" in last_segment or "turvallisuus" in last_segment or "ppe" in last_segment or "tyoturva" in last_segment:
            return {
                "ctaOtsikko": f"Paranna {industry} turvallisuusvalvonta",
                "ctaTeksti": "Saat ehdotuksen riskialueiden, turvavälineiden ja poikkeamien valvonnasta.",
                "ctaPainike": "Pyydä turvasuunnitelma",
            }
        if "laake" in last_segment or "arvo" in last_segment:
            return {
                "ctaOtsikko": f"Suojaa {industry} arvotuotteet ja lääkkeet",
                "ctaTeksti": "Saat ehdotuksen valvontaratkaisusta, joka suojaa arvokkaimmat kohteet.",
                "ctaPainike": "Pyydä suojausarvio",
            }
        if "lastaus" in last_segment or "purku" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} lastausalueen valvonta",
                "ctaTeksti": "Saat ehdotuksen lastaus- ja purkualueiden kamera- ja tapahtumavalvonnasta.",
                "ctaPainike": "Pyydä lastausarvio",
            }
        if "informointi" in last_segment or "kyltti" in last_segment:
            return {
                "ctaOtsikko": "Tarkista informoinnin ja kylttien vaatimukset",
                "ctaTeksti": "Saat ohjeet tietosuojalainsäädännön mukaiseen informointiin.",
                "ctaPainike": "Pyydä informointiarvio",
            }
        if "sailytys" in last_segment or "poisto" in last_segment or "tallennus" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} tallennusratkaisu",
                "ctaTeksti": "Saat ehdotuksen säilytysajoista, tallennusmallista ja poistokäytännöistä.",
                "ctaPainike": "Pyydä tallennusarvio",
            }
        if "luovutus" in last_segment or "pyynt" in last_segment:
            return {
                "ctaOtsikko": "Varmista tallenteiden luovutuskäytännöt",
                "ctaTeksti": "Saat selkeän prosessin viranomaispyyntöjen ja luovutusten käsittelyyn.",
                "ctaPainike": "Pyydä luovutusarvio",
            }
        if "rekisteroid" in last_segment or "oikeude" in last_segment:
            return {
                "ctaOtsikko": "Varmista rekisteröidyn oikeuksien toteutus",
                "ctaTeksti": "Saat arvion siitä, miten rekisteröityjen oikeudet toteutuvat kameravalvonnassasi.",
                "ctaPainike": "Pyydä oikeustarkistus",
            }
        if "oikeutettu" in last_segment:
            return {
                "ctaOtsikko": "Tarkista oikeutetun edun perusteet",
                "ctaTeksti": "Saat arvion oikeusperusteen kestävyydestä ja dokumentoinnista.",
                "ctaPainike": "Pyydä perustearvio",
            }
        if "dpia" in last_segment:
            return {
                "ctaOtsikko": "Selvitä DPIA-velvoitteen tarve",
                "ctaTeksti": "Saat arvion vaikutustenarvioinnin tarpeesta ja toteutusmallista.",
                "ctaPainike": "Pyydä DPIA-arvio",
            }
        if "materiaali" in last_segment or "virta" in last_segment:
            return {
                "ctaOtsikko": f"Seuraa {industry} materiaalivirtoja",
                "ctaTeksti": "Saat ehdotuksen materiaalivirtojen ja poikkeamien kamerapohjaisesta seurannasta.",
                "ctaPainike": "Pyydä seuranta-arvio",
            }
        if "luvaton" in last_segment or "dumppaus" in last_segment:
            return {
                "ctaOtsikko": f"Estä {industry} luvaton toiminta",
                "ctaTeksti": "Saat ehdotuksen valvonnasta, joka tunnistaa ja ehkäisee luvatonta käyttöä.",
                "ctaPainike": "Pyydä valvonta-arvio",
            }
        if "yoaikain" in last_segment or "miehittamat" in last_segment or "24-7" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} ympärivuorokautinen valvonta",
                "ctaTeksti": "Saat ehdotuksen 24/7-valvonnan toteutuksesta ja hälytysmallista.",
                "ctaPainike": "Pyydä 24/7-arvio",
            }
        if "maksu" in last_segment or "kassa" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} kassa- ja maksualueen valvonta",
                "ctaTeksti": "Saat ehdotuksen kassapisteiden, maksujen ja asioinnin valvonnasta.",
                "ctaPainike": "Pyydä kassa-arvio",
            }
        if "palo" in last_segment or "lampo" in last_segment or "havait" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} paloturvaratkaisu",
                "ctaTeksti": "Saat ehdotuksen lämpökameravalvonnasta ja palontorjunnan ennakoinnista.",
                "ctaPainike": "Pyydä paloturva-arvio",
            }
        if "integraatio" in last_segment or "rajapint" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} integraatioratkaisu",
                "ctaTeksti": "Saat ehdotuksen kameravalvonnan kytkennästä muihin järjestelmiin.",
                "ctaPainike": "Pyydä integraatioarvio",
            }
        if "esite" in last_segment or "paattaj" in last_segment:
            return {
                "ctaOtsikko": f"Lataa {industry} päättäjän esite",
                "ctaTeksti": "Saat tiiviin esitteen, jolla perustelet hankinnan päätöksentekijöille.",
                "ctaPainike": "Lataa esite",
            }
        if "tilannekuva" in last_segment or "raportti" in last_segment:
            return {
                "ctaOtsikko": f"Rakenna {industry} tilannekuva",
                "ctaTeksti": "Saat ehdotuksen raporteista ja näkymistä, jotka tukevat päivittäistä johtamista.",
                "ctaPainike": "Pyydä raportointiarvio",
            }
        if "hatakutsu" in last_segment or "video" in last_segment:
            return {
                "ctaOtsikko": f"Suunnittele {industry} hätäkutsu- ja videoratkaisu",
                "ctaTeksti": "Saat ehdotuksen hätäpainikkeiden ja videoyhteyden toteutuksesta.",
                "ctaPainike": "Pyydä turvaratkaisu",
            }
        if "uhka" in last_segment or "hairio" in last_segment or "fyysinen" in last_segment:
            return {
                "ctaOtsikko": f"Varaudu {industry} uhka- ja häiriötilanteisiin",
                "ctaTeksti": "Saat ehdotuksen valvonnasta, joka tukee ennaltaehkäisyä ja reagointia.",
                "ctaPainike": "Pyydä turvasuunnitelma",
            }
        if "yksityisyys" in last_segment or "yksilon" in last_segment:
            return {
                "ctaOtsikko": f"Varmista {industry} yksityisyydensuoja",
                "ctaTeksti": "Saat arvion yksityisyydensuojan toteutumisesta kameravalvonnassasi.",
                "ctaPainike": "Pyydä yksityisyysarvio",
            }
        if "vastuut" in last_segment:
            return {
                "ctaOtsikko": f"Selvitä {industry} vastuut ja dokumentointi",
                "ctaTeksti": "Saat selkeän mallin vastuunjaosta ja dokumentoinnista.",
                "ctaPainike": "Pyydä vastuumalli",
            }

        # Generic sub-page fallback with industry context
        topic = last_segment.replace("-", " ")
        otsikko = f"Pyydä {industry} kohdennettu suunnitelma"
        if len(otsikko) > 50:
            otsikko = f"Pyydä kohdennettu suunnitelma"
        return {
            "ctaOtsikko": otsikko,
            "ctaTeksti": f"Saat ehdotuksen, joka vastaa juuri sinun kohteesi tarpeisiin.",
            "ctaPainike": "Pyydä suunnitelma",
        }

    # --- RULE 10: Anchor/industry pages (e.g., kameravalvonta/teollisuuteen) ---
    if industry and len(slug_parts) == 2:
        return {
            "ctaOtsikko": f"Pyydä {industry} kamerakartoitus",
            "ctaTeksti": f"Saat kokonaisratkaisun, joka on suunniteltu juuri sinun toimialasi tarpeisiin.",
            "ctaPainike": "Pyydä toimialakartoitus",
        }

    # --- RULE 11: Technology anchor pages (silo 3) ---
    if silo == "3":
        tech_names = {
            "ai-kameravalvonta": ("AI-kameravalvonnan", "Pyydä AI-arvio"),
            "videoanalytiikka": ("videoanalytiikan", "Pyydä analytiikka-arvio"),
            "lampokamerat": ("lämpökameraratkaisun", "Pyydä lämpökamera-arvio"),
            "kasvojentunnistus": ("kasvojentunnistuksen", "Pyydä tunnistusarvio"),
            "lpr-anpr": ("rekisterikilpitunnistuksen", "Pyydä LPR-arvio"),
            "ptz-kamerat": ("PTZ-kameraratkaisun", "Pyydä PTZ-arvio"),
            "henkiloturvakamerat-ppe-pte": ("henkilöturvakameraratkaisun", "Pyydä turva-arvio"),
            "pilvi-ja-hybridi": ("pilvi- ja hybridiratkaisun", "Pyydä pilviarvio"),
            "vsaas-kameravalvonta-palveluna": ("VSaaS-palvelumallin", "Pyydä palvelumalliarvio"),
            "tallennus-ja-sailytysratkaisut": ("tallennusratkaisun", "Pyydä tallennusarvio"),
            "verkkotekniikka-ja-tietoturva": ("verkkotekniikka-arvion", "Pyydä verkkoarvio"),
            "automaatiot-ja-halytykset": ("automaatio- ja hälytysratkaisun", "Pyydä automaatioarvio"),
            "integraatiot-ja-rajapinnat": ("integraatioratkaisun", "Pyydä integraatioarvio"),
            "kayttooikeudet-ja-roolit": ("käyttöoikeusmallin", "Pyydä käyttöoikeusarvio"),
            "etahallinta-ilman-avoimia-portteja": ("turvallisen etähallinnan", "Pyydä etähallinta-arvio"),
            "teknologia": ("teknologiakokonaisuuden", "Pyydä teknologia-arvio"),
        }
        if last_segment in tech_names:
            gen, btn = tech_names[last_segment]
            return {
                "ctaOtsikko": f"Selvitä {gen} sopivuus",
                "ctaTeksti": "Saat arvion siitä, miten ratkaisu sopii juuri sinun kohteesi tarpeisiin.",
                "ctaPainike": btn,
            }
        return {
            "ctaOtsikko": "Selvitä oikea teknologiaratkaisu",
            "ctaTeksti": "Saat arvion siitä, mikä teknologia tuo todellista hyötyä kohteessasi.",
            "ctaPainike": "Pyydä teknologia-arvio",
        }

    # --- RULE 12: Legal silo anchor pages (silo 4) ---
    if silo == "4":
        legal_names = {
            "laki-suomessa": ("Tarkista kameravalvonnan lainmukaisuus", "Pyydä lakitarkistus"),
            "gdpr": ("Varmista GDPR-vaatimukset kameravalvonnassa", "Pyydä GDPR-tarkistus"),
            "tyopaikalla": ("Tarkista työpaikan kameravalvonnan laillisuus", "Pyydä työpaikkatarkistus"),
            "sailytysajat-ja-poistokaytannot": ("Tarkista säilytysajat ja poistokäytännöt", "Pyydä säilytysaika-arvio"),
            "tallenteiden-luovutus-ja-viranomaispyynnot": ("Varmista tallenteiden luovutuskäytäntö", "Pyydä luovutusarvio"),
            "rekisteroidyn-oikeudet": ("Varmista rekisteröidyn oikeuksien toteutus", "Pyydä oikeustarkistus"),
            "oikeutettu-etu": ("Tarkista oikeutetun edun perusteet", "Pyydä perustearvio"),
            "dpia-ja-riskienarviointi": ("Selvitä DPIA-velvoitteen tarve", "Pyydä DPIA-arvio"),
            "informointi-ja-kyltit": ("Tarkista informoinnin vaatimukset", "Pyydä informointiarvio"),
        }
        if last_segment in legal_names:
            otsikko, btn = legal_names[last_segment]
            return {
                "ctaOtsikko": otsikko,
                "ctaTeksti": "Saat asiantuntija-arvion vaatimuksista ja käytännön toimenpiteistä.",
                "ctaPainike": btn,
            }
        return {
            "ctaOtsikko": "Tarkista kameravalvonnan lakivaatimukset",
            "ctaTeksti": "Saat arvion tietosuoja- ja lainsäädäntövaatimuksista kohteessasi.",
            "ctaPainike": "Pyydä lakitarkistus",
        }

    # --- FINAL FALLBACK: Generic but slightly improved ---
    if industry:
        return {
            "ctaOtsikko": f"Pyydä {industry} kamerakartoitus",
            "ctaTeksti": "Saat räätälöidyn ehdotuksen, joka vastaa kohteesi todellisiin tarpeisiin.",
            "ctaPainike": "Pyydä kartoitus",
        }

    return {
        "ctaOtsikko": "Pyydä kohteen kamerakartoitus",
        "ctaTeksti": "Saat räätälöidyn ehdotuksen kamerapaikoista, tallennuksesta ja hallinnasta.",
        "ctaPainike": "Pyydä kartoitus",
    }


def truncate_field(value, max_len):
    """Truncate a field to max length, cutting at last space if needed."""
    if len(value) <= max_len:
        return value
    truncated = value[:max_len]
    last_space = truncated.rfind(" ")
    if last_space > max_len // 2:
        truncated = truncated[:last_space]
    return truncated


def update_file(filepath, new_cta):
    """Update a markdown file's CTA fields in the frontmatter."""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Truncate to limits
    new_cta["ctaOtsikko"] = truncate_field(new_cta["ctaOtsikko"], 50)
    new_cta["ctaTeksti"] = truncate_field(new_cta["ctaTeksti"], 120)
    new_cta["ctaPainike"] = truncate_field(new_cta["ctaPainike"], 25)

    # Replace CTA fields in frontmatter
    # Handle potential multiline YAML values for ctaTeksti
    for field in ["ctaOtsikko", "ctaTeksti", "ctaPainike"]:
        # Match field with possible multiline continuation
        pattern = rf"(^{field}:)\s*.+?(?=\n[a-zA-Z]|\n---)"
        replacement = rf"\1 {new_cta[field]}"

        new_content = re.sub(pattern, replacement, content, count=1, flags=re.MULTILINE | re.DOTALL)
        if new_content != content:
            content = new_content
        else:
            # Simple single-line replacement as fallback
            pattern_simple = rf"^({field}:)\s*.+$"
            content = re.sub(pattern_simple, rf"\1 {new_cta[field]}", content, count=1, flags=re.MULTILINE)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def needs_cta_fix(fields):
    """Check if the page needs a CTA fix: either has default CTA or was partially
    updated by a previous run (truncated text etc.)."""
    # Case 1: Exact default CTA
    if has_default_cta(fields):
        return True
    # Case 2: ctaOtsikko was truncated (ends with incomplete word or just industry name)
    otsikko = fields.get("ctaOtsikko", "")
    # Detect truncation: otsikko ending with a word that doesn't form a complete phrase
    truncated_endings = [
        "infrastruktuurin", "logistiikkakohteen", "teollisuuskohteen",
        "itsepalvelumyymälän", "lämpökameravalvonnan",
        "analytiikkamahdollisuude",  # truncated 'analytiikkamahdollisuudet'
    ]
    for ending in truncated_endings:
        if otsikko.endswith(ending):
            return True
    # Case 3: ctaOtsikko has exactly 50 chars (may be truncated)
    if len(otsikko) == 50:
        return True
    # Case 4: File was processed but with old industry names that we've since shortened
    if "logistiikkakohteen" in otsikko or "teollisuuskohteen" in otsikko or "itsepalvelumyymälän" in otsikko or "lämpökameravalvonnan" in otsikko or "kriittisen infrastruktuurin" in otsikko:
        return True
    # Case 5: ctaPainike was truncated (incomplete word)
    btn = fields.get("ctaPainike", "")
    if btn.endswith("paikallinen") or btn.endswith("suunnitelm") or btn.endswith("dokumentointisuunni"):
        return True
    return False


def main():
    import sys
    repair_mode = "--repair" in sys.argv

    files = glob.glob(os.path.join(BASE, "**", "*.md"), recursive=True)
    total = len(files)
    generic_count = 0
    updated_count = 0
    skipped = []
    updates = []

    for filepath in sorted(files):
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        fields = parse_frontmatter(content)

        if repair_mode:
            if not needs_cta_fix(fields):
                continue
        else:
            if not has_default_cta(fields):
                continue

        generic_count += 1
        slug = fields.get("slug", "")
        title = fields.get("title", "")
        mini_silo = fields.get("miniSilo", "")
        silo = fields.get("silo", "")

        new_cta = generate_cta(slug, title, mini_silo, silo)

        # Truncate to limits
        new_cta["ctaOtsikko"] = truncate_field(new_cta["ctaOtsikko"], 50)
        new_cta["ctaTeksti"] = truncate_field(new_cta["ctaTeksti"], 120)
        new_cta["ctaPainike"] = truncate_field(new_cta["ctaPainike"], 25)

        # Verify new CTA is different from default
        if new_cta["ctaOtsikko"] == DEFAULT_CTA_OTSIKKO and new_cta["ctaTeksti"] == DEFAULT_CTA_TEKSTI:
            skipped.append(filepath)
            continue

        # Skip if CTA is already identical to what we'd generate
        if (fields.get("ctaOtsikko") == new_cta["ctaOtsikko"]
                and fields.get("ctaTeksti") == new_cta["ctaTeksti"]
                and fields.get("ctaPainike") == new_cta["ctaPainike"]):
            continue

        update_file(filepath, new_cta)
        updated_count += 1
        rel_path = os.path.relpath(filepath, BASE)
        updates.append({
            "file": rel_path,
            "slug": slug,
            "ctaOtsikko": new_cta["ctaOtsikko"],
            "ctaTeksti": new_cta["ctaTeksti"],
            "ctaPainike": new_cta["ctaPainike"],
        })

    # Report
    print(f"=" * 70)
    print(f"CTA-KORJAUS: YHTEENVETO")
    print(f"=" * 70)
    print(f"Tiedostoja yhteensä:           {total}")
    print(f"Geneerinen CTA löytyi:         {generic_count}")
    print(f"Päivitetty:                    {updated_count}")
    print(f"Ohitettu (ei muutosta):        {len(skipped)}")
    print()

    print(f"PÄIVITETYT SIVUT:")
    print(f"-" * 70)
    for u in updates:
        print(f"  {u['slug']}")
        print(f"    ctaOtsikko: {u['ctaOtsikko']}")
        print(f"    ctaTeksti:  {u['ctaTeksti']}")
        print(f"    ctaPainike: {u['ctaPainike']}")
        print()

    if skipped:
        print(f"OHITETUT (geneerinen CTA säilyi):")
        print(f"-" * 70)
        for s in skipped:
            print(f"  {os.path.relpath(s, BASE)}")

    # Validation
    print()
    print(f"VALIDOINTI:")
    print(f"-" * 70)
    otsikot = [u["ctaOtsikko"] for u in updates]
    tekstit = [u["ctaTeksti"] for u in updates]
    dup_otsikot = set([o for o in otsikot if otsikot.count(o) > 3])
    long_otsikot = [u for u in updates if len(u["ctaOtsikko"]) > 50]
    long_tekstit = [u for u in updates if len(u["ctaTeksti"]) > 120]
    long_painikkeet = [u for u in updates if len(u["ctaPainike"]) > 25]

    if dup_otsikot:
        print(f"  VAROITUS: Toistuvia ctaOtsikkoja (>3 kertaa):")
        for d in dup_otsikot:
            count = otsikot.count(d)
            print(f"    '{d}' ({count} kertaa)")
    else:
        print(f"  OK: Ei liikaa toistuvia ctaOtsikkoja.")

    if long_otsikot:
        print(f"  VAROITUS: ctaOtsikko yli 50 merkkiä: {len(long_otsikot)} kpl")
    else:
        print(f"  OK: Kaikki ctaOtsikot max 50 merkkiä.")

    if long_tekstit:
        print(f"  VAROITUS: ctaTeksti yli 120 merkkiä: {len(long_tekstit)} kpl")
    else:
        print(f"  OK: Kaikki ctaTekstit max 120 merkkiä.")

    if long_painikkeet:
        print(f"  VAROITUS: ctaPainike yli 25 merkkiä: {len(long_painikkeet)} kpl")
    else:
        print(f"  OK: Kaikki ctaPainikkeet max 25 merkkiä.")


if __name__ == "__main__":
    main()
