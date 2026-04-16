"""
Päivittää hero-kuvat ja inline-kuvat kontekstuaalisesti jokaiselle sivulle.
Käy läpi koko sivusto ja asettaa sopivia kuvia aiheen mukaan.
"""
import os
import re
import glob

CONTENT_DIR = "D:/design/src/content/sivut"

# ============================================================
# HERO-KUVAT: tiedostonimen perusteella sopiva hero-kuva
# Järjestetty yksityiskohtaisimmasta yleisimpään
# ============================================================

HERO_KUVAT = {
    # --- APTEEKKI ---
    "apteekkeihin--laakekaapit": "/images/kameravalvonta-sisatila.jpg",
    "apteekkeihin--asiakas-ja-myyntialueet": "/images/apteekki-terveys.jpg",
    "apteekkeihin--uhka-ja-hairiotilanteet": "/images/valvomo-turvahenkilosto.jpg",
    "apteekkeihin--laki-gdpr": "/images/gdpr-sormenjalkikuva.avif",
    "apteekkeihin--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "apteekkeihin--etakaytto": "/images/etakaytto-laitteet.png",
    "apteekkeihin--faq": "/images/apteekki-terveys.jpg",
    "apteekkeihin": "/images/apteekki-kuva.jpg",

    # --- HOIVAKODEILLE ---
    "hoivakodeille--ulkoalueet": "/images/kameravalvonta-ulkotila.jpg",
    "hoivakodeille--hatakutsupainikkeet": "/images/kameravalvonta-sisatila.jpg",
    "hoivakodeille--laaketurvallisuuden": "/images/gdpr-sormenjalkikuva.avif",
    "hoivakodeille--laki-gdpr": "/images/gdpr-sormenjalkikuva.avif",
    "hoivakodeille--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "hoivakodeille--analytiikka": "/images/teknologia-data.jpg",
    "hoivakodeille--keskitetty-hallinta": "/images/kamera-naytto-1.jpg",
    "hoivakodeille--etakaytto": "/images/etakaytto-laitteet.png",
    "hoivakodeille--faq": "/images/hoiva-terveyskeskus.jpg",
    "hoivakodeille": "/images/hoiva-terveyskeskus.jpg",

    # --- MAATILOILLE ---
    "maatiloille-ja-maatalouteen--piha-alueet": "/images/kameravalvonta-ulkotila.jpg",
    "maatiloille-ja-maatalouteen--rakennukset-ja-varastot": "/images/teollisuus-varasto.jpg",
    "maatiloille-ja-maatalouteen--ilkivalta": "/images/kameravalvonta-ulkotila.jpg",
    "maatiloille-ja-maatalouteen--etavalvonta": "/images/kamera-naytto-3.jpg",
    "maatiloille-ja-maatalouteen--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "maatiloille-ja-maatalouteen--etakaytto": "/images/etakaytto-laitteet.png",
    "maatiloille-ja-maatalouteen--faq": "/images/ulkotyo-turvallisuuskypara.jpg",
    "maatiloille-ja-maatalouteen": "/images/ulkotyo-turvallisuuskypara.jpg",

    # --- MYYMÄLÄ ---
    "myymalan-myymalavarkaudet": "/images/varkaus-ehkaisy.jpg",
    "myymalan-laki-ja-henkilosto": "/images/gdpr-sormenjalkikuva.avif",
    "myymalan-liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "myymalan-ai": "/images/ai-ihmistunnistus.png",
    "myymalan-etakaytto": "/images/etakaytto-laitteet.png",
    "myymalan-hinta": "/images/kamerajarjestelma-naytto.png",
    "myymalan-kameravalvonta--faq": "/images/myymala-kauppa.jpg",
    "myymalan-kameravalvonta": "/images/myymala-kauppa.jpg",

    # --- RAVINTOLAT ---
    "ravintoloihin--varaston-ja-taka": "/images/kameravalvonta-sisatila.jpg",
    "ravintoloihin--kassojen-ja-myynnin": "/images/kamera-naytto-2.jpg",
    "ravintoloihin--jarjestyksenvalvonnan": "/images/valvomo-turvahenkilosto.jpg",
    "ravintoloihin--laki-ja-henkilosto": "/images/gdpr-sormenjalkikuva.avif",
    "ravintoloihin--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "ravintoloihin--analytiikka": "/images/teknologia-data.jpg",
    "ravintoloihin--etakaytto": "/images/etakaytto-laitteet.png",
    "ravintoloihin--faq": "/images/ravintola-kahvila.jpg",
    "ravintoloihin": "/images/ravintola-kahvila.jpg",

    # --- OPPILAITOKSET / KOULUT ---
    "oppilaitoksiin-ja-kouluihin--pihat-sisaankaynnit": "/images/kameravalvonta-ulkotila.jpg",
    "oppilaitoksiin-ja-kouluihin--sisaympariston-hyvinvoinnin": "/images/kameravalvonta-sisatila.jpg",
    "oppilaitoksiin-ja-kouluihin--reaaliaikaiset-halytykset": "/images/valvomo-turvahenkilosto.jpg",
    "oppilaitoksiin-ja-kouluihin--hairiotilanteiden": "/images/kamera-naytto-4.jpg",
    "oppilaitoksiin-ja-kouluihin--hoyry-ja-aerosolihavainnointi": "/images/lampokamera-laite.png",
    "oppilaitoksiin-ja-kouluihin--kuvaaminen-ja-gdpr": "/images/gdpr-sormenjalkikuva.avif",
    "oppilaitoksiin-ja-kouluihin--tietosuojayhteensopiva": "/images/tietoturva-nayttoja.jpg",
    "oppilaitoksiin-ja-kouluihin--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "oppilaitoksiin-ja-kouluihin--kouluturvallisuus": "/images/valvomo-turvahenkilosto.jpg",
    "oppilaitoksiin-ja-kouluihin--etakaytto": "/images/etakaytto-laitteet.png",
    "oppilaitoksiin-ja-kouluihin--faq": "/images/koulu-oppilaitos.jpg",
    "oppilaitoksiin-ja-kouluihin": "/images/koulu-oppilaitos.jpg",

    # --- PALVELUASUMINEN ---
    "palveluasumiseen--sisaankaynnit-ja-ulkoalueet": "/images/kameravalvonta-ulkotila.jpg",
    "palveluasumiseen--yhteiset-tilat": "/images/kameravalvonta-sisatila.jpg",
    "palveluasumiseen--laki-gdpr": "/images/gdpr-sormenjalkikuva.avif",
    "palveluasumiseen--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "palveluasumiseen--tilannekuva": "/images/teknologia-data.jpg",
    "palveluasumiseen--keskitetty-hallinta": "/images/kamera-naytto-1.jpg",
    "palveluasumiseen--etakaytto": "/images/etakaytto-laitteet.png",
    "palveluasumiseen--faq": "/images/hoiva-terveyskeskus.jpg",
    "palveluasumiseen": "/images/hoiva-terveyskeskus.jpg",

    # --- PIENYRITYKSET ---
    "pienyrityksille--edulliset-ratkaisut": "/images/kamerajarjestelma-naytto.png",
    "pienyrityksille--hinta-ja-kayttoonotto": "/images/kamerajarjestelma-naytto.png",
    "pienyrityksille--laki-gdpr": "/images/gdpr-sormenjalkikuva.avif",
    "pienyrityksille--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "pienyrityksille--etakaytto-ilman-it-osaamista": "/images/etakaytto-laitteet.png",
    "pienyrityksille--etakaytto": "/images/etakaytto-laitteet.png",
    "pienyrityksille--faq": "/images/kollegat-kadulla.jpg",
    "pienyrityksille": "/images/kollegat-kadulla.jpg",

    # --- YRITYS ---
    "yritykselle--laki-gdpr": "/images/gdpr-sormenjalkikuva.avif",
    "yritykselle--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "yritykselle--jarjestelma": "/images/kamerajarjestelma-pro.png",
    "yritykselle--hinta": "/images/kamerajarjestelma-naytto.png",
    "yritykselle--kayttotarkoitukset": "/images/kameravalvonta-yritys.jpg",
    "yritykselle--etakaytto": "/images/etakaytto-laitteet.png",
    "yritykselle--faq": "/images/yritys-kuva.jpg",
    "yritykselle": "/images/kameravalvonta-yritys.jpg",

    # --- SILO-2: TEOLLISUUS ---
    "teollisuuteen--tyoturvallisuus-ja-ppe": "/images/ulkotyo-turvallisuuskypara.jpg",
    "teollisuuteen--tuotantoalueiden-valvonta": "/images/tehdas-1.jpg",
    "teollisuuteen--riskialueiden-rajattu": "/images/teollisuus-halli.jpg",
    "teollisuuteen--perimetri-ja-aluevalvonta": "/images/kameravalvonta-ulkotila.jpg",
    "teollisuuteen--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "teollisuuteen--ajoneuvojen-ja-kaluston": "/images/parkki-valvonta.avif",
    "teollisuuteen--teollisuuden-gdpr": "/images/gdpr-sormenjalkikuva.avif",
    "teollisuuteen--etakaytto": "/images/etakaytto-laitteet.png",
    "teollisuuteen--faq": "/images/teollisuus-halli.jpg",
    "teollisuuteen": "/images/teollisuus-halli.jpg",

    # --- LOGISTIIKKA ---
    "logistiikkaan-ja-varastoihin--lastaus-ja-purkualueet": "/images/logistiikka-satama.jpg",
    "logistiikkaan-ja-varastoihin--ajoneuvojen": "/images/lpr-rekisterikilpi.jpg",
    "logistiikkaan-ja-varastoihin--reklamaatiot": "/images/kamera-naytto-3.jpg",
    "logistiikkaan-ja-varastoihin--ai-poikkeamien": "/images/ai-ihmistunnistus.png",
    "logistiikkaan-ja-varastoihin--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "logistiikkaan-ja-varastoihin--tietosuoja": "/images/gdpr-sormenjalkikuva.avif",
    "logistiikkaan-ja-varastoihin--etakaytto": "/images/etakaytto-laitteet.png",
    "logistiikkaan-ja-varastoihin--faq": "/images/teollisuus-varasto.jpg",
    "logistiikkaan-ja-varastoihin": "/images/teollisuus-varasto.jpg",

    # --- SATAMA ---
    "satamiin--ajoneuvo-ja-konttiliikenne": "/images/lpr-rekisterikilpi.jpg",
    "satamiin--isps-alueiden-valvonta": "/images/kameravalvonta-ulkotila.jpg",
    "satamiin--jaljitettavyys": "/images/kamera-naytto-3.jpg",
    "satamiin--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "satamiin--viranomaisvaatimukset": "/images/gdpr-sormenjalkikuva.avif",
    "satamiin--etakaytto": "/images/etakaytto-laitteet.png",
    "satamiin--faq": "/images/logistiikka-satama.jpg",
    "satamiin": "/images/logistiikka-satama.jpg",

    # --- ALUEVALVONTA ---
    "aluevalvontaan-ja-ulkotiloihin--ai-liiketunnistus": "/images/ai-ihmistunnistus.png",
    "aluevalvontaan-ja-ulkotiloihin--kulkureitit-ja-ajoneuvoliikenne": "/images/lpr-rekisterikilpi.jpg",
    "aluevalvontaan-ja-ulkotiloihin--piha-alueet": "/images/kameravalvonta-ulkotila.jpg",
    "aluevalvontaan-ja-ulkotiloihin--informointi-ja-gdpr": "/images/gdpr-sormenjalkikuva.avif",
    "aluevalvontaan-ja-ulkotiloihin--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "aluevalvontaan-ja-ulkotiloihin--etakaytto": "/images/etakaytto-laitteet.png",
    "aluevalvontaan-ja-ulkotiloihin--faq": "/images/kameravalvonta-ulkotila.jpg",
    "aluevalvontaan-ja-ulkotiloihin": "/images/kameravalvonta-ulkotila.jpg",

    # --- ITSEPALVELUMYYMÄLÄT ---
    "itsepalvelymyymalat-24-7--ai-vaarinkaytosten": "/images/ai-ihmistunnistus.png",
    "itsepalvelymyymalat-24-7--sisaankaynnit-ja-maksut": "/images/myymala-keypadi.png",
    "itsepalvelymyymalat-24-7--yksityisyys": "/images/gdpr-sormenjalkikuva.avif",
    "itsepalvelymyymalat-24-7--ketjumallit": "/images/kamerajarjestelma-naytto.png",
    "itsepalvelymyymalat-24-7--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "itsepalvelymyymalat-24-7--etakaytto": "/images/etakaytto-laitteet.png",
    "itsepalvelymyymalat-24-7--faq": "/images/myymala-kauppa.jpg",
    "itsepalvelymyymalat-24-7": "/images/myymala-keypadi.png",
    "itsepalvelumyymalat-24-7--faq": "/images/myymala-kauppa.jpg",

    # --- KRIITTINEN INFRASTRUKTUURI ---
    "kriittiseen-infrastruktuuriin--fyysinen-turvallisuus": "/images/teollisuus-halli.jpg",
    "kriittiseen-infrastruktuuriin--tietoturva-ja-verkko": "/images/tietoturva-nayttoja.jpg",
    "kriittiseen-infrastruktuuriin--saantely-ja-viranomais": "/images/gdpr-sormenjalkikuva.avif",
    "kriittiseen-infrastruktuuriin--audit-trail": "/images/kamera-naytto-4.jpg",
    "kriittiseen-infrastruktuuriin--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "kriittiseen-infrastruktuuriin--etakaytto": "/images/etakaytto-laitteet.png",
    "kriittiseen-infrastruktuuriin--faq": "/images/teollisuus-halli.jpg",
    "kriittiseen-infrastruktuuriin": "/images/teollisuus-halli.jpg",

    # --- PALOTORJUNTA ---
    "palotorjunta-lampokameroilla--varhainen-palon": "/images/lampokamera.png",
    "palotorjunta-lampokameroilla--teollisuus-ja-varastot": "/images/teollisuus-halli.jpg",
    "palotorjunta-lampokameroilla--integraatiot-halytyksiin": "/images/halytinlaitteet.jpg",
    "palotorjunta-lampokameroilla--vastuut-ja-dokumentointi": "/images/gdpr-sormenjalkikuva.avif",
    "palotorjunta-lampokameroilla--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "palotorjunta-lampokameroilla--etakaytto": "/images/etakaytto-laitteet.png",
    "palotorjunta-lampokameroilla--faq": "/images/lampokamera-laite.png",
    "palotorjunta-lampokameroilla": "/images/lampokamera-laite.png",

    # --- KIERRÄTYSPISTEET ---
    "kierratyspisteet-ja-lajitteluasemat--luvaton-dumppaus": "/images/kameravalvonta-ulkotila.jpg",
    "kierratyspisteet-ja-lajitteluasemat--aluevalvonta": "/images/kameravalvonta-ulkotila.jpg",
    "kierratyspisteet-ja-lajitteluasemat--gdpr": "/images/gdpr-sormenjalkikuva.avif",
    "kierratyspisteet-ja-lajitteluasemat--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "kierratyspisteet-ja-lajitteluasemat--viranomaisyhteistyo": "/images/valvomo-turvahenkilosto.jpg",
    "kierratyspisteet-ja-lajitteluasemat--etakaytto": "/images/etakaytto-laitteet.png",
    "kierratyspisteet-ja-lajitteluasemat--esite-paattajille": "/images/kollegat-kadulla.jpg",
    "kierratyspisteet-ja-lajitteluasemat": "/images/kameravalvonta-ulkotila.jpg",

    # --- KIERTOTALOUS ---
    "kiertotalouden-yleiskohteet--ilkivalta": "/images/kameravalvonta-ulkotila.jpg",
    "kiertotalouden-yleiskohteet--materiaalivirrat": "/images/teollisuus-varasto.jpg",
    "kiertotalouden-yleiskohteet--gdpr-julkisessa": "/images/gdpr-sormenjalkikuva.avif",
    "kiertotalouden-yleiskohteet--ai-poikkeamahalytykset": "/images/ai-ihmistunnistus.png",
    "kiertotalouden-yleiskohteet--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "kiertotalouden-yleiskohteet--etakaytto": "/images/etakaytto-laitteet.png",
    "kiertotalouden-yleiskohteet--faq": "/images/ulkotyo-turvallisuuskypara.jpg",
    "kiertotalouden-yleiskohteet": "/images/ulkotyo-turvallisuuskypara.jpg",

    # --- KYLMÄASEMAT ---
    "kylmaasemat-ja-itsepalvelupisteet--yoaikainen-toiminta": "/images/kameravalvonta-ulkotila.jpg",
    "kylmaasemat-ja-itsepalvelupisteet--vaarinkaytto": "/images/varkaus-ehkaisy.jpg",
    "kylmaasemat-ja-itsepalvelupisteet--miehittamattomat": "/images/kamera-naytto-3.jpg",
    "kylmaasemat-ja-itsepalvelupisteet--automaatiot": "/images/etakaytto-laitteet.png",
    "kylmaasemat-ja-itsepalvelupisteet--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "kylmaasemat-ja-itsepalvelupisteet--etakaytto": "/images/etakaytto-laitteet.png",
    "kylmaasemat-ja-itsepalvelupisteet--faq": "/images/myymala-keypadi.png",
    "kylmaasemat-ja-itsepalvelupisteet": "/images/myymala-keypadi.png",

    # --- VAATIVAT YMPÄRISTÖT ---
    "vaativat-ymparistot--liiketoimintadata": "/images/ai-ihmistunnistus.png",
    "vaativat-ymparistot--etakaytto": "/images/etakaytto-laitteet.png",
    "vaativat-ymparistot": "/images/teollisuus-hitsaus.avif",

    # --- SILO-3: TEKNOLOGIA ---
    "ai-kameravalvonta": "/images/ai-ihmistunnistus.png",
    "automaatiot-ja-halytykset": "/images/halytinlaitteet.jpg",
    "etahallinta-ilman-avoimia-portteja": "/images/etakaytto-laitteet.png",
    "henkiloturvakamerat-ppe-pte": "/images/ulkotyo-turvallisuuskypara.jpg",
    "integraatiot-ja-rajapinnat": "/images/teknologia-data.jpg",
    "kasvojentunnistus": "/images/kasvojentunnistus.jpg",
    "kayttooikeudet-ja-roolit": "/images/tietoturva-nayttoja.jpg",
    "lampokamerat": "/images/lampokamera-laite.png",
    "lpr-anpr": "/images/lpr-rekisterikilpi.jpg",
    "pilvi-ja-hybridi": "/images/kamerajarjestelma-naytto.png",
    "ptz-kamerat": "/images/kamera-kollaasi.jpg",
    "tallennus-ja-sailytysratkaisut": "/images/kamera-naytto-4.jpg",
    "teknologia--faq": "/images/kamerajarjestelma-pro.png",
    "teknologia": "/images/kamerajarjestelma-pro.png",
    "verkkotekniikka-ja-tietoturva": "/images/tietoturva-nayttoja.jpg",
    "videoanalytiikka": "/images/ai-ihmistunnistus.png",
    "vsaas-kameravalvonta-palveluna": "/images/screen-2026-1.jpg",

    # --- SILO-4: GDPR / LAKI ---
    "dpia-ja-riskienarviointi": "/images/tietoturva-nayttoja.jpg",
    "gdpr--faq": "/images/gdpr-sormenjalkikuva.avif",
    "gdpr": "/images/gdpr-sormenjalkikuva.avif",
    "informointi-ja-kyltit": "/images/taloyhtio-lakisaateiset.png",
    "laki-suomessa": "/images/gdpr-sormenjalkikuva.avif",
    "oikeutettu-etu": "/images/tietoturva-nayttoja.jpg",
    "rekisteroidyn-oikeudet": "/images/gdpr-sormenjalkikuva.avif",
    "sailytysajat-ja-poistokaytannot": "/images/kamera-naytto-4.jpg",
    "tallenteiden-luovutus-ja-viranomaispyynnot": "/images/tietoturva-nayttoja.jpg",
    "tyopaikalla": "/images/toimisto-tyopaikka.jpg",

    # --- SILO-5: PAIKKAKUNNAT ---
    "helsinki": "/images/kaupunkinakyma.jpg",
    "tampere": "/images/kaupunkinakyma.jpg",
    "turku": "/images/kaupunkinakyma.jpg",
    "varsinais-suomi": "/images/moderni-rakennus.jpg",
    "paikkakunnat--faq": "/images/kaupunkinakyma.jpg",

    # --- SILO-6: PALVELUT / HINTA ---
    "hinta--faq": "/images/kamerajarjestelma-naytto.png",
    "hinta": "/images/kamerajarjestelma-naytto.png",
    "huolto-yllapito-ja-elinkaaripalvelu": "/images/kamerajarjestelma-pro.png",
    "kameravalvonnan-paivittaminen": "/images/kamera-evoluutio.jpg",
    "kartoitus-ja-kuntotarkastus": "/images/yritys-tyontekija.jpg",
    "leasing-ja-palvelumallit": "/images/screen-2026-2.jpg",
    "lisapalvelut-omiin-kameroihin": "/images/lisakamerat.png",
    "tallennuskapasiteetin-laajennus": "/images/kamera-naytto-4.jpg",

    # --- YLEISET ---
    "etakaytto": "/images/etakaytto-laitteet.png",
    "liiketoimintadata-analytiikka": "/images/ai-ihmistunnistus.png",
    "kameravalvonta": "/images/kamera-kollaasi.jpg",
}

# ============================================================
# INLINE-KUVAPOOLIT: aiheen mukaan
# Käytetään inline-kuvien päivittämiseen
# ============================================================

INLINE_POOLIT = {
    # Apteekki
    "apteekkeihin": [
        "/images/apteekki-kuva.jpg",
        "/images/apteekki-terveys.jpg",
        "/images/kameravalvonta-sisatila.jpg",
        "/images/kamera-naytto-2.jpg",
        "/images/valvomo-turvahenkilosto.jpg",
        "/images/gdpr-sormenjalkikuva.avif",
    ],
    # Hoiva
    "hoivakodeille": [
        "/images/hoiva-terveyskeskus.jpg",
        "/images/kameravalvonta-sisatila.jpg",
        "/images/valvomo-turvahenkilosto.jpg",
        "/images/kamera-naytto-1.jpg",
        "/images/gdpr-sormenjalkikuva.avif",
        "/images/etakaytto-laitteet.png",
    ],
    # Palveluasuminen
    "palveluasumiseen": [
        "/images/hoiva-terveyskeskus.jpg",
        "/images/kameravalvonta-sisatila.jpg",
        "/images/valvomo-turvahenkilosto.jpg",
        "/images/kamera-naytto-1.jpg",
        "/images/gdpr-sormenjalkikuva.avif",
        "/images/kameravalvonta-ulkotila.jpg",
    ],
    # Maatila
    "maatiloille": [
        "/images/ulkotyo-turvallisuuskypara.jpg",
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/teollisuus-varasto.jpg",
        "/images/kamera-naytto-3.jpg",
        "/images/etakaytto-laitteet.png",
        "/images/moderni-rakennus.jpg",
    ],
    # Myymälä
    "myymalan": [
        "/images/myymala-kauppa.jpg",
        "/images/varkaus-ehkaisy.jpg",
        "/images/myymala-keypadi.png",
        "/images/kameravalvonta-sisatila.jpg",
        "/images/kamera-naytto-1.jpg",
        "/images/ai-ihmistunnistus.png",
    ],
    # Itsepalvelumyymälä
    "itsepalvel": [
        "/images/myymala-keypadi.png",
        "/images/myymala-kauppa.jpg",
        "/images/ai-ihmistunnistus.png",
        "/images/kameravalvonta-sisatila.jpg",
        "/images/kamera-naytto-2.jpg",
        "/images/etakaytto-laitteet.png",
    ],
    # Ravintola
    "ravintoloihin": [
        "/images/ravintola-kahvila.jpg",
        "/images/ravintola-ovianturi.png",
        "/images/kameravalvonta-sisatila.jpg",
        "/images/kamera-naytto-2.jpg",
        "/images/valvomo-turvahenkilosto.jpg",
        "/images/myymala-kauppa.jpg",
    ],
    # Oppilaitos
    "oppilaitoksiin": [
        "/images/koulu-oppilaitos.jpg",
        "/images/kameravalvonta-sisatila.jpg",
        "/images/valvomo-turvahenkilosto.jpg",
        "/images/kamera-naytto-2.jpg",
        "/images/gdpr-sormenjalkikuva.avif",
        "/images/kameravalvonta-ulkotila.jpg",
    ],
    # Pienyritys
    "pienyrityksille": [
        "/images/kollegat-kadulla.jpg",
        "/images/kameravalvonta-yritys.jpg",
        "/images/kamerajarjestelma-naytto.png",
        "/images/yritys-tyontekija.jpg",
        "/images/toimisto-tyopaikka.jpg",
        "/images/etakaytto-laitteet.png",
    ],
    # Yritys
    "yritykselle": [
        "/images/kameravalvonta-yritys.jpg",
        "/images/yritys-kuva.jpg",
        "/images/toimisto-tyopaikka.jpg",
        "/images/kollegat-kadulla.jpg",
        "/images/kamerajarjestelma-pro.png",
        "/images/screen-2026-1.jpg",
    ],
    # Teollisuus
    "teollisuuteen": [
        "/images/teollisuus-halli.jpg",
        "/images/tehdas-1.jpg",
        "/images/tehdas-2.jpg",
        "/images/factory-workers.jpg",
        "/images/ulkotyo-turvallisuuskypara.jpg",
        "/images/teollisuus-hitsaus.avif",
        "/images/teollisuus-varasto.jpg",
        "/images/teollisuus-tyontekijat.jpg",
    ],
    # Logistiikka
    "logistiikkaan": [
        "/images/logistiikka-satama.jpg",
        "/images/teollisuus-varasto.jpg",
        "/images/lpr-rekisterikilpi.jpg",
        "/images/parkki-valvonta.avif",
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/kamera-naytto-3.jpg",
    ],
    # Satama
    "satamiin": [
        "/images/logistiikka-satama.jpg",
        "/images/lpr-rekisterikilpi.jpg",
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/teollisuus-varasto.jpg",
        "/images/kamera-naytto-3.jpg",
        "/images/parkki-valvonta.avif",
    ],
    # Aluevalvonta / ulkotila
    "aluevalvontaan": [
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/dome-kamerat.png",
        "/images/viuhka-1.png",
        "/images/viuhka-3.png",
        "/images/lpr-rekisterikilpi.jpg",
        "/images/ulkotyo-turvallisuuskypara.jpg",
    ],
    # Kriittinen infrastruktuuri
    "kriittiseen-infrastruktuuriin": [
        "/images/teollisuus-halli.jpg",
        "/images/tietoturva-nayttoja.jpg",
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/kamera-naytto-4.jpg",
        "/images/valvomo-turvahenkilosto.jpg",
        "/images/gdpr-sormenjalkikuva.avif",
    ],
    # Palotorjunta
    "palotorjunta": [
        "/images/lampokamera.png",
        "/images/lampokamera-laite.png",
        "/images/lampotila-seuranta.png",
        "/images/halytinlaitteet.jpg",
        "/images/teollisuus-halli.jpg",
        "/images/kamera-tarkkuus.png",
    ],
    # Kierrätyspisteet
    "kierratyspisteet": [
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/ulkotyo-turvallisuuskypara.jpg",
        "/images/moderni-rakennus.jpg",
        "/images/kamera-naytto-3.jpg",
        "/images/ai-ihmistunnistus.png",
    ],
    # Kiertotalous
    "kiertotalouden": [
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/ulkotyo-turvallisuuskypara.jpg",
        "/images/teollisuus-varasto.jpg",
        "/images/ai-ihmistunnistus.png",
        "/images/kamera-naytto-3.jpg",
    ],
    # Kylmäasemat
    "kylmaasemat": [
        "/images/myymala-keypadi.png",
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/kamera-naytto-2.jpg",
        "/images/ai-ihmistunnistus.png",
        "/images/etakaytto-laitteet.png",
    ],
    # Vaativat ympäristöt
    "vaativat-ymparistot": [
        "/images/teollisuus-hitsaus.avif",
        "/images/teollisuus-halli.jpg",
        "/images/kameralinssi-lahikuva.png",
        "/images/kamera-tarkkuus.png",
        "/images/ulkotyo-turvallisuuskypara.jpg",
    ],
    # AI-kameravalvonta
    "ai-kameravalvonta": [
        "/images/ai-ihmistunnistus.png",
        "/images/ihmistunnistus.jpg",
        "/images/auto-ihmistunnistus.png",
        "/images/teknologia-data.jpg",
        "/images/kasvot-tunnistus.jpg",
    ],
    # Automaatiot
    "automaatiot": [
        "/images/halytinlaitteet.jpg",
        "/images/halytinjarjestelma.png",
        "/images/kamera-naytto-1.jpg",
        "/images/etakaytto-laitteet.png",
        "/images/teknologia-data.jpg",
    ],
    # Etähallinta
    "etahallinta": [
        "/images/etakaytto-laitteet.png",
        "/images/dmss-mobiilisovellus.png",
        "/images/laitteet-puhelin-pc.png",
        "/images/kamera-naytto-2.jpg",
        "/images/tietoturva-nayttoja.jpg",
    ],
    # PPE / henkilöturva
    "henkiloturvakamerat": [
        "/images/ulkotyo-turvallisuuskypara.jpg",
        "/images/factory-workers.jpg",
        "/images/teollisuus-tyontekijat.jpg",
        "/images/ai-ihmistunnistus.png",
        "/images/ihmistunnistus.jpg",
    ],
    # Integraatiot
    "integraatiot": [
        "/images/teknologia-data.jpg",
        "/images/tietoturva-nayttoja.jpg",
        "/images/kamera-naytto-4.jpg",
        "/images/screen-2026-1.jpg",
        "/images/laitteet-puhelin-pc.png",
    ],
    # Kasvojentunnistus
    "kasvojentunnistus": [
        "/images/kasvojentunnistus.jpg",
        "/images/kasvot-tunnistus.jpg",
        "/images/ai-ihmistunnistus.png",
        "/images/ihmistunnistus.jpg",
        "/images/ihmistunnistus-kuva.jpg",
    ],
    # Käyttöoikeudet
    "kayttooikeudet": [
        "/images/tietoturva-nayttoja.jpg",
        "/images/gdpr-sormenjalkikuva.avif",
        "/images/kamera-naytto-4.jpg",
        "/images/screen-2026-2.jpg",
    ],
    # Lämpökamerat
    "lampokamerat": [
        "/images/lampokamera-laite.png",
        "/images/lampokamera.png",
        "/images/lampotila-seuranta.png",
        "/images/kamera-tarkkuus.png",
        "/images/yokamera-kuva.png",
    ],
    # LPR / ANPR
    "lpr-anpr": [
        "/images/lpr-rekisterikilpi.jpg",
        "/images/parkki-valvonta.avif",
        "/images/auto-ihmistunnistus.png",
        "/images/kameravalvonta-ulkotila.jpg",
    ],
    # Pilvi / hybridi
    "pilvi-ja-hybridi": [
        "/images/kamerajarjestelma-naytto.png",
        "/images/screen-2026-1.jpg",
        "/images/teknologia-data.jpg",
        "/images/tietoturva-nayttoja.jpg",
    ],
    # PTZ-kamerat
    "ptz-kamerat": [
        "/images/kamera-kollaasi.jpg",
        "/images/dome-kamerat.png",
        "/images/kameralinssi-lahikuva.png",
        "/images/viuhka-2.png",
        "/images/viuhka-4.png",
    ],
    # Tallennus
    "tallennus": [
        "/images/kamera-naytto-4.jpg",
        "/images/kamerajarjestelma-naytto.png",
        "/images/kamera-naytto-1.jpg",
        "/images/screen-2026-2.jpg",
    ],
    # Teknologia (yleinen)
    "teknologia": [
        "/images/kamerajarjestelma-pro.png",
        "/images/kamera-kollaasi.jpg",
        "/images/viuhka-1.png",
        "/images/viuhka-5.png",
        "/images/kameralinssi-lahikuva.png",
    ],
    # Verkkotekniikka
    "verkkotekniikka": [
        "/images/tietoturva-nayttoja.jpg",
        "/images/teknologia-data.jpg",
        "/images/screen-2026-1.jpg",
        "/images/kamera-naytto-4.jpg",
    ],
    # Videoanalytiikka
    "videoanalytiikka": [
        "/images/ai-ihmistunnistus.png",
        "/images/ihmistunnistus.jpg",
        "/images/auto-ihmistunnistus.png",
        "/images/teknologia-data.jpg",
        "/images/kamera-naytto-3.jpg",
    ],
    # VSaaS
    "vsaas": [
        "/images/screen-2026-1.jpg",
        "/images/kamerajarjestelma-naytto.png",
        "/images/etakaytto-laitteet.png",
        "/images/screen-2026-2.jpg",
    ],
    # GDPR
    "gdpr": [
        "/images/gdpr-sormenjalkikuva.avif",
        "/images/tietoturva-nayttoja.jpg",
        "/images/taloyhtio-gdpr.png",
        "/images/taloyhtio-lakisaateiset.png",
        "/images/teknologia-data.jpg",
    ],
    # Laki
    "laki": [
        "/images/gdpr-sormenjalkikuva.avif",
        "/images/tietoturva-nayttoja.jpg",
        "/images/taloyhtio-lakisaateiset.png",
        "/images/teknologia-data.jpg",
    ],
    # DPIA
    "dpia": [
        "/images/tietoturva-nayttoja.jpg",
        "/images/gdpr-sormenjalkikuva.avif",
        "/images/teknologia-data.jpg",
    ],
    # Informointi / kyltit
    "informointi": [
        "/images/taloyhtio-lakisaateiset.png",
        "/images/taloyhtio-gdpr.png",
        "/images/gdpr-sormenjalkikuva.avif",
    ],
    # Sailytysajat
    "sailytysajat": [
        "/images/kamera-naytto-4.jpg",
        "/images/tietoturva-nayttoja.jpg",
        "/images/gdpr-sormenjalkikuva.avif",
    ],
    # Tallenteiden luovutus
    "tallenteiden-luovutus": [
        "/images/tietoturva-nayttoja.jpg",
        "/images/gdpr-sormenjalkikuva.avif",
        "/images/kamera-naytto-4.jpg",
    ],
    # Tyopaikalla
    "tyopaikalla": [
        "/images/toimisto-tyopaikka.jpg",
        "/images/kollegat-kadulla.jpg",
        "/images/yritys-tyontekija.jpg",
        "/images/gdpr-sormenjalkikuva.avif",
    ],
    # Paikkakunnat
    "helsinki": [
        "/images/kaupunkinakyma.jpg",
        "/images/moderni-rakennus.jpg",
        "/images/kameravalvonta-yritys.jpg",
        "/images/kollegat-kadulla.jpg",
    ],
    "tampere": [
        "/images/kaupunkinakyma.jpg",
        "/images/moderni-rakennus.jpg",
        "/images/kameravalvonta-yritys.jpg",
        "/images/kollegat-kadulla.jpg",
    ],
    "turku": [
        "/images/kaupunkinakyma.jpg",
        "/images/logistiikka-satama.jpg",
        "/images/kameravalvonta-yritys.jpg",
        "/images/moderni-rakennus.jpg",
    ],
    "varsinais-suomi": [
        "/images/moderni-rakennus.jpg",
        "/images/kaupunkinakyma.jpg",
        "/images/kameravalvonta-ulkotila.jpg",
    ],
    "paikkakunnat": [
        "/images/kaupunkinakyma.jpg",
        "/images/moderni-rakennus.jpg",
        "/images/kameravalvonta-yritys.jpg",
    ],
    # Hinta
    "hinta": [
        "/images/kamerajarjestelma-naytto.png",
        "/images/kamerajarjestelma-pro.png",
        "/images/screen-2026-1.jpg",
        "/images/kollegat-kadulla.jpg",
    ],
    # Huolto
    "huolto": [
        "/images/kamerajarjestelma-pro.png",
        "/images/kamera-evoluutio.jpg",
        "/images/yritys-tyontekija.jpg",
        "/images/kameralinssi-lahikuva.png",
    ],
    # Kameravalvonnan päivittäminen
    "kameravalvonnan-paivittaminen": [
        "/images/kamera-evoluutio.jpg",
        "/images/kameravalvonta-evoluutio.jpg",
        "/images/kamerajarjestelma-pro.png",
        "/images/kamera-kollaasi.jpg",
    ],
    # Kartoitus
    "kartoitus": [
        "/images/yritys-tyontekija.jpg",
        "/images/turva-asiantuntija.jpg",
        "/images/kollegat-kadulla.jpg",
        "/images/kamerajarjestelma-naytto.png",
    ],
    # Leasing
    "leasing": [
        "/images/screen-2026-2.jpg",
        "/images/kollegat-kadulla.jpg",
        "/images/kamerajarjestelma-naytto.png",
        "/images/yritys-kuva.jpg",
    ],
    # Lisäpalvelut
    "lisapalvelut": [
        "/images/lisakamerat.png",
        "/images/kamerajarjestelma-pro.png",
        "/images/kamera-naytto-1.jpg",
        "/images/viuhka-5.png",
    ],
    # Tallennuskapasiteetti
    "tallennuskapasiteetin": [
        "/images/kamera-naytto-4.jpg",
        "/images/kamerajarjestelma-naytto.png",
        "/images/screen-2026-2.jpg",
    ],
    # Kameravalvonta (yleinen)
    "kameravalvonta": [
        "/images/kamera-kollaasi.jpg",
        "/images/kamerajarjestelma-pro.png",
        "/images/dome-kamerat.png",
        "/images/viuhka-1.png",
        "/images/viuhka-2.png",
        "/images/kamera-naytto-1.jpg",
        "/images/kamera-naytto-2.jpg",
        "/images/kamera-naytto-3.jpg",
        "/images/kamera-naytto-4.jpg",
    ],
    # Etäkäyttö (yleinen)
    "etakaytto": [
        "/images/etakaytto-laitteet.png",
        "/images/dmss-mobiilisovellus.png",
        "/images/laitteet-puhelin-pc.png",
        "/images/kamera-naytto-2.jpg",
        "/images/screen-2026-1.jpg",
    ],
    # Liiketoimintadata (yleinen)
    "liiketoimintadata": [
        "/images/ai-ihmistunnistus.png",
        "/images/teknologia-data.jpg",
        "/images/ihmistunnistus.jpg",
        "/images/kamera-naytto-3.jpg",
    ],
    # Default
    "default": [
        "/images/kameravalvonta-sisatila.jpg",
        "/images/kameravalvonta-ulkotila.jpg",
        "/images/kameravalvonta-yritys.jpg",
        "/images/kamera-kollaasi.jpg",
        "/images/valvomo-turvahenkilosto.jpg",
        "/images/teknologia-data.jpg",
        "/images/screen-2026-1.jpg",
        "/images/kamera-naytto-1.jpg",
        "/images/kamera-naytto-2.jpg",
    ],
}


def etsi_hero_kuva(tiedostonimi: str) -> str | None:
    """Etsii sopivimman hero-kuvan tiedostonimelle."""
    nimi = tiedostonimi.replace(".md", "").replace(".mdx", "")
    # Yritä löytää täsmällinen tai alku-match pitkimmästä lyhyimpään
    for avain, kuva in sorted(HERO_KUVAT.items(), key=lambda x: -len(x[0])):
        if nimi.startswith(avain) or nimi == avain:
            return kuva
    return None


def etsi_inline_pooli(tiedostonimi: str) -> list:
    """Etsii sopivimman inline-kuvapoolin tiedostonimelle."""
    nimi = tiedostonimi.replace(".md", "").replace(".mdx", "").lower()
    # Yritä löytää paras pooli tiedostonimen alun perusteella
    for avain in sorted(INLINE_POOLIT.keys(), key=lambda x: -len(x)):
        if avain in nimi or nimi.startswith(avain):
            return INLINE_POOLIT[avain]
    return INLINE_POOLIT["default"]


# Globaali laskuri inline-kuville (tasainen jakautuminen)
inline_laskuri = {}


def valitse_inline_kuva(pooli: list, kaytetty_tassa_tiedostossa: set) -> str:
    """Valitsee vähiten käytetyn kuvan poolista, välttäen toistojon samassa tiedostossa."""
    # Ensin yritä löytää kuva jota ei ole vielä käytetty tässä tiedostossa
    jarjestetty = sorted(pooli, key=lambda k: inline_laskuri.get(k, 0))
    for kuva in jarjestetty:
        if kuva not in kaytetty_tassa_tiedostossa:
            inline_laskuri[kuva] = inline_laskuri.get(kuva, 0) + 1
            kaytetty_tassa_tiedostossa.add(kuva)
            return kuva
    # Jos kaikki käytetty, valitse vähiten käytetty
    valittu = jarjestetty[0]
    inline_laskuri[valittu] = inline_laskuri.get(valittu, 0) + 1
    return valittu


def paivita_hero_kuva(sisalto: str, uusi_hero: str) -> tuple[str, bool]:
    """Päivittää heroKuva-kentän frontmatterissa."""
    pattern = re.compile(r'^(heroKuva:\s*)(.+)$', re.MULTILINE)
    match = pattern.search(sisalto)
    if match:
        vanha = match.group(2).strip()
        if vanha != uusi_hero:
            uusi = pattern.sub(rf'\g<1>{uusi_hero}', sisalto)
            return uusi, True
    return sisalto, False


def paivita_inline_kuvat(sisalto: str, pooli: list) -> tuple[str, bool]:
    """Päivittää inline-kuvat sopivilla kuvilla."""
    kuva_pattern = re.compile(r'(!\[[^\]]*\]\()(/images/[^)]+)(\))')
    matches = list(kuva_pattern.finditer(sisalto))

    if not matches:
        return sisalto, False

    uusi_sisalto = sisalto
    muutettu = False
    kaytetty_tassa = set()

    for match in matches:
        uusi_kuva = valitse_inline_kuva(pooli, kaytetty_tassa)
        vanha_kuva = match.group(2)
        if uusi_kuva != vanha_kuva:
            uusi_sisalto = uusi_sisalto.replace(
                match.group(0),
                f"{match.group(1)}{uusi_kuva}{match.group(3)}",
                1
            )
            muutettu = True

    return uusi_sisalto, muutettu


def kasittele_tiedosto(polku: str) -> tuple[bool, bool]:
    """Käsittelee yhden tiedoston. Palauttaa (hero_muutettu, inline_muutettu)."""
    with open(polku, 'r', encoding='utf-8') as f:
        sisalto = f.read()

    tiedostonimi = os.path.basename(polku)
    hero_muutettu = False
    inline_muutettu = False
    uusi_sisalto = sisalto

    # Hero-kuvan päivitys
    uusi_hero = etsi_hero_kuva(tiedostonimi)
    if uusi_hero:
        uusi_sisalto, hero_muutettu = paivita_hero_kuva(uusi_sisalto, uusi_hero)

    # Inline-kuvien päivitys
    pooli = etsi_inline_pooli(tiedostonimi)
    uusi_sisalto, inline_muutettu = paivita_inline_kuvat(uusi_sisalto, pooli)

    if hero_muutettu or inline_muutettu:
        with open(polku, 'w', encoding='utf-8') as f:
            f.write(uusi_sisalto)

    return hero_muutettu, inline_muutettu


# Käy läpi kaikki tiedostot
tiedostot = glob.glob(f"{CONTENT_DIR}/**/*.md", recursive=True)
tiedostot += glob.glob(f"{CONTENT_DIR}/**/*.mdx", recursive=True)

hero_lkm = 0
inline_lkm = 0
for polku in sorted(tiedostot):
    hero_m, inline_m = kasittele_tiedosto(polku)
    if hero_m:
        hero_lkm += 1
    if inline_m:
        inline_lkm += 1

print(f"Hero-kuvat päivitetty: {hero_lkm} tiedostossa")
print(f"Inline-kuvat päivitetty: {inline_lkm} tiedostossa")
print(f"\nInline-kuvajakauma:")
for kuva, lkm in sorted(inline_laskuri.items(), key=lambda x: -x[1]):
    print(f"  {lkm:3d}x  {kuva}")
