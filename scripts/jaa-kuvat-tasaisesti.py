"""
Jakaa inline-kuvat tasaisesti sisältösivujen kesken.
Sama kuva saa esiintyä max 3-4 kertaa.
"""
import os
import re
import glob

CONTENT_DIR = "D:/design/src/content/sivut"

# Kuvapooli — kuva-konteksti-pari
# Ryhmitelty aiheen mukaan, valitaan tiedostonimen perusteella
KUVAPOOLI = {
    # Kameravalvonta yleinen
    "kamera": [
        "/images/kameravalvonta-sisatila.jpg",
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/kamera-kollaasi.jpg",
        "/images/kamerajarjestelma-naytto.png",
        "/images/kamerajarjestelma-pro.png",
        "/images/kameralinssi-lahikuva.png",
        "/images/kamera-evoluutio.jpg",
        "/images/kamera-tarkkuus.png",
        "/images/kamera-naytto-1.jpg",
        "/images/kamera-naytto-2.jpg",
        "/images/kamera-naytto-3.jpg",
        "/images/kamera-naytto-4.jpg",
        "/images/kamerat-viuhka-dahua.jpg",
        "/images/dome-kamerat.png",
        "/images/yokamera-kuva.png",
        "/images/yokamera-nakyvyys.png",
        "/images/malliesimerkki-1.jpg",
        "/images/malliesimerkki-2.jpg",
        "/images/viuhka-1.png",
        "/images/viuhka-2.png",
        "/images/viuhka-3.png",
        "/images/viuhka-4.png",
        "/images/viuhka-5.png",
        "/images/viuhka-6.png",
    ],
    # Apteekki
    "apteekki": [
        "/images/apteekki-kuva.jpg",
        "/images/apteekki-terveys.jpg",
        "/images/kameravalvonta-sisatila.jpg",
        "/images/kamera-naytto-2.jpg",
        "/images/valvomo-turvahenkilosto.jpg",
    ],
    # Hoiva / terveys
    "hoiva": [
        "/images/hoiva-terveyskeskus.jpg",
        "/images/valvomo-turvahenkilosto.jpg",
        "/images/kameravalvonta-sisatila.jpg",
        "/images/kamera-naytto-1.jpg",
    ],
    # Teollisuus / varasto
    "teollisuus": [
        "/images/teollisuus-halli.jpg",
        "/images/teollisuus-varasto.jpg",
        "/images/teollisuus-3d.jpg",
        "/images/teollisuus-hitsaus.avif",
        "/images/tehdas-1.jpg",
        "/images/tehdas-2.jpg",
        "/images/kamera-naytto-4.jpg",
        "/images/factory-workers.jpg",
        "/images/ulkotyo-turvallisuuskypara.jpg",
    ],
    # Logistiikka / satama
    "logistiikka": [
        "/images/logistiikka-satama.jpg",
        "/images/parkki-valvonta.avif",
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/lpr-rekisterikilpi.jpg",
        "/images/teollisuus-varasto.jpg",
        "/images/kamera-naytto-3.jpg",
    ],
    # Myymälä / kauppa
    "myymala": [
        "/images/myymala-kauppa.jpg",
        "/images/ravintola-kahvila.jpg",
        "/images/kameravalvonta-sisatila.jpg",
        "/images/kamera-naytto-1.jpg",
        "/images/malliesimerkki-1.jpg",
    ],
    # Ravintola
    "ravintola": [
        "/images/ravintola-kahvila.jpg",
        "/images/myymala-kauppa.jpg",
        "/images/kameravalvonta-sisatila.jpg",
        "/images/kamera-naytto-2.jpg",
    ],
    # GDPR / laki / tietoturva
    "gdpr": [
        "/images/gdpr-sormenjalkikuva.avif",
        "/images/tietoturva-nayttoja.jpg",
        "/images/teknologia-data.jpg",
        "/images/kasvojentunnistus.jpg",
    ],
    # Toimisto / yritys
    "yritys": [
        "/images/kameravalvonta-yritys.jpg",
        "/images/toimisto-tyopaikka.jpg",
        "/images/yritys-kuva.jpg",
        "/images/yritys-tyontekija.jpg",
        "/images/kollegat-kadulla.jpg",
        "/images/tila-sisatila.jpg",
        "/images/screen-2026-1.jpg",
        "/images/screen-2026-2.jpg",
        "/images/kamera-naytto-1.jpg",
    ],
    # AI / teknologia
    "ai": [
        "/images/ai-ihmistunnistus.png",
        "/images/auto-ihmistunnistus.png",
        "/images/ihmistunnistus-kuva.jpg",
        "/images/ihmistunnistus.jpg",
        "/images/kasvojentunnistus.jpg",
        "/images/kasvot-tunnistus.jpg",
        "/images/teknologia-data.jpg",
        "/images/tietoturva-nayttoja.jpg",
    ],
    # Lämpökamera / palo
    "lampokamera": [
        "/images/lampokamera-laite.png",
        "/images/lampokamera.png",
        "/images/lampotila-seuranta.png",
        "/images/kamera-tarkkuus.png",
    ],
    # LPR / rekisteri
    "lpr": [
        "/images/lpr-rekisterikilpi.jpg",
        "/images/parkki-valvonta.avif",
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/auto-ihmistunnistus.png",
    ],
    # Koulu / oppilaitos
    "koulu": [
        "/images/koulu-oppilaitos.jpg",
        "/images/kameravalvonta-sisatila.jpg",
        "/images/kamera-naytto-2.jpg",
        "/images/valvomo-turvahenkilosto.jpg",
    ],
    # Oletuspooli
    "default": [
        "/images/kameravalvonta-sisatila.jpg",
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/kameravalvonta-yritys.jpg",
        "/images/toimisto-tyopaikka.jpg",
        "/images/teknologia-data.jpg",
        "/images/valvomo-turvahenkilosto.jpg",
        "/images/tietoturva-nayttoja.jpg",
        "/images/yritys-kuva.jpg",
        "/images/kollegat-kadulla.jpg",
        "/images/moderni-rakennus.jpg",
        "/images/screen-2026-1.jpg",
        "/images/screen-2026-2.jpg",
        "/images/kamera-naytto-1.jpg",
        "/images/kamera-naytto-2.jpg",
        "/images/kamera-naytto-3.jpg",
        "/images/kamera-naytto-4.jpg",
    ],
}

# Laske kuinka monta kertaa kukin kuva on käytetty
kuva_laskuri = {}

def valitse_kuva(tiedostonimi: str, pooli: list, laskuri: dict, max_toistot: int = 4) -> str:
    """Valitsee kuvan poolista niin ettei sama toistu liikaa."""
    # Järjestä pooli käyttökertojen mukaan (vähiten käytetty ensin)
    jarjestetty = sorted(pooli, key=lambda k: laskuri.get(k, 0))
    for kuva in jarjestetty:
        if laskuri.get(kuva, 0) < max_toistot:
            laskuri[kuva] = laskuri.get(kuva, 0) + 1
            return kuva
    # Jos kaikki yli rajan, valitse vähiten käytetty
    valittu = jarjestetty[0]
    laskuri[valittu] = laskuri.get(valittu, 0) + 1
    return valittu

def tunnista_konteksti(tiedostonimi: str) -> str:
    """Tunnistaa tiedostonimen perusteella sopivan kuvakontekstin."""
    nimi = tiedostonimi.lower()
    if "apteekki" in nimi:
        return "apteekki"
    elif "hoiva" in nimi or "palveluasuminen" in nimi:
        return "hoiva"
    elif "teollisuus" in nimi or "varasto" in nimi or "tehdas" in nimi:
        return "teollisuus"
    elif "logistiikka" in nimi or "satama" in nimi:
        return "logistiikka"
    elif "myymala" in nimi or "kauppa" in nimi or "itsepalvelu" in nimi:
        return "myymala"
    elif "ravintola" in nimi:
        return "ravintola"
    elif "gdpr" in nimi or "laki" in nimi or "tietoturva" in nimi:
        return "gdpr"
    elif "ai" in nimi or "analytiikka" in nimi or "tunnistus" in nimi:
        return "ai"
    elif "lampokamera" in nimi or "palo" in nimi:
        return "lampokamera"
    elif "lpr" in nimi or "rekisteri" in nimi or "anpr" in nimi:
        return "lpr"
    elif "koulu" in nimi or "oppilaitos" in nimi:
        return "koulu"
    elif "kamera" in nimi:
        return "kamera"
    else:
        return "default"

def kasittele_tiedosto(polku: str, laskuri: dict) -> bool:
    """Käsittelee yhden tiedoston ja korvaa toistuvat kuvat."""
    with open(polku, 'r', encoding='utf-8') as f:
        sisalto = f.read()

    # Etsi kaikki inline-kuvat
    kuva_pattern = re.compile(r'(!\[[^\]]*\]\()(/images/[^)]+)(\))')
    matches = list(kuva_pattern.finditer(sisalto))

    if not matches:
        return False

    tiedostonimi = os.path.basename(polku)
    konteksti = tunnista_konteksti(tiedostonimi)
    pooli = KUVAPOOLI.get(konteksti, KUVAPOOLI["default"])

    uusi_sisalto = sisalto
    muutettu = False

    for match in matches:
        vanha_kuva = match.group(2)
        uusi_kuva = valitse_kuva(tiedostonimi, pooli, laskuri)

        if uusi_kuva != vanha_kuva:
            # Korvaa tämä yksittäinen osuma
            uusi_sisalto = uusi_sisalto.replace(
                match.group(0),
                f"{match.group(1)}{uusi_kuva}{match.group(3)}",
                1
            )
            muutettu = True

    if muutettu:
        with open(polku, 'w', encoding='utf-8') as f:
            f.write(uusi_sisalto)

    return muutettu

# Käy läpi kaikki sisältötiedostot
tiedostot = glob.glob(f"{CONTENT_DIR}/**/*.md", recursive=True)
tiedostot += glob.glob(f"{CONTENT_DIR}/**/*.mdx", recursive=True)

muutettu_lkm = 0
for polku in sorted(tiedostot):
    if kasittele_tiedosto(polku, kuva_laskuri):
        muutettu_lkm += 1

print(f"Muutettu: {muutettu_lkm} tiedostoa")
print(f"\nKuvajakauma:")
for kuva, lkm in sorted(kuva_laskuri.items(), key=lambda x: -x[1]):
    print(f"  {lkm:3d}x  {kuva}")
