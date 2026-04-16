# Rakenneanalyysi — securityfi-site

**Päivämäärä:** 2026-04-01
**Tila:** Vaiheet 1–7 valmis (kaikki auditoinnit tehty, GEO/SEO-raportti laadittu)

---

## 1. Projektin nykytila

Sisältö on kokonaisuudessaan Word-dokumentissa (`source/2026 Sisältö Final KAIKKI_1.3.docx`) ja valikkorakenne Excel-tiedostossa (`source/valikkorakenne.xlsx`). Content-kansiot (`content/silo-1/` ... `content/silo-6/`) ovat tyhjiä — sisältöä ei ole vielä purettu markdown-tiedostoiksi. Myöskään teknistä kehystä (Hugo, Astro, Next.js tms.) ei ole vielä valittu tai konfiguroitu.

---

## 2. Siilorakenne — yhteenveto

| Siilo | Nimi | Sivuja | Tarkoitus |
|-------|------|--------|-----------|
| 1 | Kameravalvonta (toimialat & peruskohteet) | 83 | Toimialakohtaiset ratkaisut + siilon juurisivut |
| 2 | Vaativat ympäristöt & erikoiskohteet | 86 | Erikoistuneet kohteet ja vaativat olosuhteet |
| 3 | Teknologia | 16 | Teknologiat, laitetyypit, analytiikka |
| 4 | GDPR & laki | 9 | Juridinen, tietosuoja, sääntely |
| 5 | Paikkakunnat | 4 | Alueelliset laskeutumissivut |
| 6 | Hinta | 7 | Hinnoittelu, palvelumallit, elinkaari |
| **Yhteensä** | | **205** | |

### Siilojen painotus
- Siilot 1 ja 2 muodostavat **82 %** kaikista sivuista (169/205)
- Siilot 3–6 ovat kompakteja tukisiiloja (36 sivua yhteensä)
- Jako on intenttien kannalta looginen: toimiala/kohde vs. teknologia vs. laki vs. paikka vs. hinta

---

## 3. Minisiilorakenne

### Siilo 1 — Minisiilot (9 kpl)

| Minisiilo | Sivuja | Ankkurisivu |
|-----------|--------|-------------|
| Yritykset | 8 | kameravalvonta/yritykselle/ |
| Pienyritykset | 8 | kameravalvonta/pienyrityksille/ |
| Myymälät | 8 | kameravalvonta/myymalan-kameravalvonta/ |
| Apteekit | 8 | kameravalvonta/apteekkeihin/ |
| Ravintolat | 9 | kameravalvonta/ravintoloihin/ |
| Oppilaitokset | 12 | kameravalvonta/oppilaitoksiin-ja-kouluihin/ |
| Maatilat | 8 | kameravalvonta/maatiloille-ja-maatalouteen/ |
| Hoivakodit | 10 | kameravalvonta/hoivakodeille/ |
| Palveluasuminen | 9 | kameravalvonta/palveluasumiseen/ |

**Lisäksi 3 siilon juurisivua:** kameravalvonta/, liiketoimintadata-analytiikka/, etakaytto/

### Siilo 2 — Minisiilot (11 kpl)

| Minisiilo | Sivuja | Ankkurisivu |
|-----------|--------|-------------|
| Vaativat ympäristöt (juuri) | 3 | kameravalvonta/vaativat-ymparistot/ |
| Teollisuus | 10 | kameravalvonta/teollisuuteen/ |
| Logistiikka & varastot | 9 | kameravalvonta/logistiikkaan-ja-varastoihin/ |
| Kriittinen infrastruktuuri | 8 | kameravalvonta/kriittiseen-infrastruktuuriin/ |
| Satamat | 8 | kameravalvonta/satamiin/ |
| Aluevalvonta & ulkotilat | 8 | kameravalvonta/aluevalvontaan-ja-ulkotiloihin/ |
| Palotorjunta (lämpökamerat) | 8 | kameravalvonta/palotorjunta-lampokameroilla/ |
| Kiertotalous (yleis) | 8 | kameravalvonta/kiertotalouden-yleiskohteet/ |
| Kierrätyspisteet | 8 | kameravalvonta/kierratyspisteet-ja-lajitteluasemat/ |
| Kylmäasemat | 8 | kameravalvonta/kylmaasemat-ja-itsepalvelupisteet/ |
| Itsepalvelumyymälät 24/7 | 8 | kameravalvonta/itsepalvelymyymalat-24-7/ |

### Siilot 3–6 — Ei minisiiloja (tasaiset rakenteet)
- Siilo 3: 16 itsenäistä teknologiasivua
- Siilo 4: 9 itsenäistä juridista sivua
- Siilo 5: 4 paikkakuntasivua
- Siilo 6: 7 hinta-/palvelusivua

---

## 4. Havaitut ongelmat ja riskit

### 4.1 KRIITTINEN: Slug-epäjohdonmukaisuus

**56 slugia** (Siilon 1 alkuosa, sivut 1.0–1.6) alkavat ILMAN /-etuliitettä:
```
kameravalvonta/yritykselle/
```

**149 slugia** (Siilon 1 loppuosa + Siilot 2–6) alkavat /-etuliitteellä:
```
/kameravalvonta/hoivakodeille/
```

**Toimenpide:** Yhtenäistettävä — kaikki slugit joko /-etuliitteellä tai ilman. Suositus: ILMAN /-etuliitettä (suhteelliset polut), koska domain lisätään julkaisussa.

### 4.2 FAQ-sivuilta puuttuu AI-vastausblokki ja CTA

**17 FAQ-sivua** ilman AI-vastausblokkia, **18 FAQ-sivua** ilman CTA:ta.

Tämä voi olla tarkoituksellinen valinta (FAQ-sivuilla päärooli on vastata kysymyksiin, ei ohjata konversioon). Kuitenkin:
- **AI-vastausblokki** olisi hyödyllinen GEO-näkyvyyden kannalta myös FAQ-sivuilla
- **CTA** voisi olla kevyt ("Haluatko tarkemman arvion? Pyydä kartoitus") myös FAQ-sivuilla

**Toimenpide:** Päätös käyttäjältä — lisätäänkö FAQ-sivuille AI-vastausblokki ja/tai CTA.

### 4.3 FAQ-sisällön eriytys — HYVÄ

FAQ-sisältö on johdonmukaisesti **omilla FAQ-sivuillaan** jokaisessa minisiilossa. Ei-FAQ-sivuilla ei ole FAQ-osioita. Tämä on CLAUDE.md:n sääntöjen mukainen ja oikein.

**Huomio:** FAQ-sivuja on vain Siiloissa 1 ja 2 (18 kpl). Siilot 3–6 eivät sisällä FAQ-sivuja. Harkittava, tarvitaanko FAQ-sivuja myös teknologia-, laki-, paikkakunta- tai hintasiiloihin.

### 4.4 Minisiilojen sivurakenne — yhtenäisyysongelma

Useimmissa minisiiloissa on toistuva rakenne:
1. Ankkurisivu (toimiala/kohde)
2. 3–6 aihekohtaista alasivua
3. Liiketoimintadata-analytiikka
4. Etäkäyttö
5. FAQ

**Poikkeukset:**
- **Kierrätyspisteet**: sisältää `esite-paattajille/` — ainoa "esite"-tyyppinen sivu koko sivustolla
- **Oppilaitokset**: 12 sivua (laajin minisiilo) — sisältää erityissivuja kuten höyry/aerosolihavainnointi
- **Teollisuus**: 10 sivua — laajempi kuin normaali

### 4.5 Intenttien päällekkäisyysriskit

| Riski | Sivut | Analyysi |
|-------|-------|----------|
| Liiketoimintadata-analytiikka -sivujen duplikaatio | 1.0.1 (yleinen) vs. jokaisen minisiilon oma analytiikkasivu | **Eri intentti OK** — yleinen vs. toimialakohtainen, mutta meta-tasot on erotettava tarkasti |
| Etäkäyttö-sivujen duplikaatio | 1.0.2 (yleinen) vs. jokaisen minisiilon oma etäkäyttösivu | **Eri intentti OK** — sama logiikka kuin yllä |
| Laki/GDPR crossover | Siilo 4 (yleiset GDPR-sivut) vs. minisiilojen omat laki-gdpr-sivut | **Riski** — tarkistettava, etteivät meta titlet ja AI-vastausblokit ole liian samankaltaisia |
| Hoivakoti vs. palveluasuminen | Siilon 1 kaksi lähiaiheista minisiiloa | **Riski** — intenttien erottaminen vaatii tarkkuutta |
| Kiertotalous vs. kierrätyspisteet | Siilon 2 kaksi lähiaiheista minisiiloa | **Riski** — sama kuin yllä |
| Kylmäasemat vs. itsepalvelumyymälät | Siilon 2 kaksi lähiaiheista minisiiloa | **Riski** — miehittämättömyys ja 24/7-toiminta ovat yhteisiä teemoja |

### 4.6 Teknologiasiilon (3) rakenne — tasainen mutta laaja

16 sivua ilman minisiilorakennetta. Sisältää hyvin erilaisia aiheita:
- AI-analytiikka, videoanalytiikka, kasvojentunnistus (analytiikkaperhe)
- Lämpökamerat, PTZ-kamerat, henkilöturvakamerat (laitetyypit)
- Pilvi, tallennus, verkkotekniikka (infrastruktuuri)
- Käyttöoikeudet, etähallinta (hallinta)

**Riski:** Ilman ryhmittelyä navigaatio voi olla sekava 16 sivun tasaisessa listassa.

### 4.7 Paikkakuntasiilo (5) — suppea

Vain 4 sivua: Varsinais-Suomi, Turku, Helsinki, Tampere. Ei FAQ-sivuja, ei minisiiloja.

**Huomio:** Jos paikallista näkyvyyttä halutaan laajentaa, siilo on valmis laajenemaan.

---

## 5. Elementtien kattavuus

| Elementti | Olemassa | Puuttuu | Kattavuus |
|-----------|----------|---------|-----------|
| Slug | 205/205 | 0 | 100 % |
| H1 | 205/205 | 0 | 100 % |
| Meta title | 205/205 | 0 | 100 % |
| Meta description | 205/205 | 0 | 100 % |
| AI-vastausblokki | 188/205 | 17 (FAQ-sivut) | 92 % |
| CTA | 187/205 | 18 (FAQ-sivut) | 91 % |
| Sisäinen linkitys | 187/205 | 18 (FAQ-sivut) | 91 % |
| FAQ-erillissivut | 18/20 min. | — | Siilot 1–2 OK |

---

## 6. Positiiviset havainnot

1. **Sisältö on laaja ja kattava** — 205 sivua valmiina lähdetiedostossa
2. **Siilologiikka on selkeä** — 6 temaattista siiloa, joilla on omat intentit
3. **Minisiilorakenne on johdonmukainen** — toistuva kaava (ankkuri + alasivut + analytiikka + etäkäyttö + FAQ)
4. **FAQ-sisältö on eriytetty oikein** — omilla sivuillaan, ei levinnyt muihin sivuihin
5. **AI-vastausblokit ovat kattavat** — 188/205 sivulla
6. **CTA:t ovat intentin mukaisia** — jokaisella sivulla oma kontekstuaalinen CTA
7. **Valikkorakenne on dokumentoitu** — Excelissä selkeä hierarkia tasoineen

---

## 7. Vaiheittainen korjaussuunnitelma

### Vaihe 1: Slug-normalisointi
- Yhtenäistetään kaikki 205 slugia samaan muotoon (ilman /-etuliitettä)
- Dokumentoidaan slug-sääntö docs/publishing-rules.md -tiedostoon

### Vaihe 2: FAQ-sivujen täydennys (päätös käyttäjältä)
- Lisätäänkö AI-vastausblokki 17 FAQ-sivulle?
- Lisätäänkö kevyt CTA 18 FAQ-sivulle?
- Tarvitaanko FAQ-sivuja Siiloihin 3–6?

### Vaihe 3: Sisällön purku markdown-tiedostoiksi
- Puretaan Word-dokumentin sisältö silo-kansioihin
- Luodaan jokaiselle sivulle oma .md-tiedosto front matterilla (slug, title, meta title, meta description)
- Noudatetaan valikkorakenteen hierarkiaa kansiorakenteessa

### Vaihe 4: Intenttien päällekkäisyystarkistus
- Tarkistetaan meta title -uniikkius koko sivustolla
- Tarkistetaan AI-vastausblokkien eroavuus lähiaiheisilla sivuilla:
  - Hoivakoti vs. palveluasuminen
  - Kiertotalous vs. kierrätyspisteet
  - Kylmäasemat vs. itsepalvelumyymälät
  - Yleinen laki/GDPR vs. minisiilojen laki-sivut
  - Yleinen analytiikka/etäkäyttö vs. minisiilojen omat

### Vaihe 5: Sisäisen linkityksen auditointi
- Tarkistetaan, ettei sisäisiä linkkejä ole rikkinäisiä slug-muutoksen jälkeen
- Varmistetaan, että jokainen minisiilo linkittää ankkurisivulleen
- Tarkistetaan poikkilinkityksen tarkoituksenmukaisuus siilojen välillä

### Vaihe 6: Meta-tason auditointi
- H1 vs. meta title -eroavuus joka sivulla
- Meta descriptionin uniikkius
- AI-vastausblokin tiiviys ja eroavuus

### Vaihe 7: GEO/SEO-auditointi ja julkaisuvalmiusraportti
- Kokonaisarvio hakuintenttivastaavuudesta
- Schema-markup -suositukset (FAQ, LocalBusiness, HowTo)
- Julkaisuvalmiusraportin laadinta

---

## 8. Avoimet päätökset käyttäjältä

1. **Slug-muoto:** Ilman /-etuliitettä vai /-etuliitteellä?
2. **FAQ-sivujen AI-vastausblokki ja CTA:** Lisätäänkö?
3. **FAQ-sivut Siiloihin 3–6:** Tarvitaanko?
4. **Kierrätyspisteiden esite-päättäjille -sivu:** Poikkeama vai tarkoituksellinen?
5. **Tekninen kehys:** Hugo, Astro, Next.js vai muu?
6. **Sisällön purkujärjestys:** Aloitetaanko Siilo 1:stä vai tärkeimmistä sivuista?
