# SecurityFi — Sisällönhallintaohje

Tervetuloa SecurityFi-sivuston sisällönhallintaan (CloudCannon).

---

## Sivuston rakenne

Sivusto koostuu kuudesta sisältösiilosta sekä erikoissivuista:

| Kokoelma | Sijainti | Sisältö |
|----------|----------|---------|
| **Etusivu** | Etusivu-data | Hero, tiivistelmä, palvelusiilojen kortit, CTA |
| **Toimialat** | Silo 1 | Yritykset, pienyrittäjät, myymälät, apteekit, ravintolat, oppilaitokset, maatilat, hoivakodit |
| **Vaativat kohteet** | Silo 2 | Teollisuus, logistiikka, kriittinen infra, satamat, ulkotilat, lämpökamerat, kiertotalous |
| **Teknologia** | Silo 3 | AI-kameravalvonta, VSaaS, videoanalytiikka, lämpökamerat, tallennus |
| **GDPR ja laki** | Silo 4 | Tietosuoja, laki, DPIA, informointi, kyltit, työpaikka |
| **Paikkakunnat** | Silo 5 | Turku, Helsinki, Tampere ja muut alueet |
| **Hinta ja palvelut** | Silo 6 | Hinnoittelu, leasing, huolto, kartoitus |

Erikoissivut (`/tietoja/`, `/ota-yhteytta/`) ovat kehittäjäkoodia — niitä ei muokata CloudCannonissa.

---

## Sivun muokkaaminen

1. Valitse vasemmalta haluamasi kokoelma
2. Klikkaa muokattavaa sivua listasta
3. Muokkaa kentät **data-editorissa** (oikealla paneeli)
4. Tallenna — muutos menee automaattisesti Git-repoon ja sivusto julkaistaan

---

## Kenttäopas — kaikki kentät selitettynä

### SEO-kentät

| Kenttä | Ohje |
|--------|------|
| **Meta title** | Hakukonetulos. Max 60 merkkiä. Oltava uniikki. Eri kuin H1. |
| **Meta description** | Hakukonekuvaus. Max 160 merkkiä. Oltava uniikki jokaisella sivulla. |
| **H1-otsikko** | Sivun näkyvä pääotsikko. Eri kuin meta title — tarkempi tai eri näkökulma. |
| **URL-polku (slug)** | ⛔ Älä muuta julkaistulla sivulla. Rikkoo linkit ja hakukonenäkyvyyden. |

### Sisältökentät

| Kenttä | Ohje |
|--------|------|
| **AI-vastausblokki** | Violetti tiivistelmäblokki sivun alussa. GEO-optimoitu (Perplexity, ChatGPT, Gemini). Tiivistä sivun ydinkysymyksen vastaus 2–4 virkkeeseen. Oltava uniikki. |
| **AI-vastauksen otsikko** | Valinnainen. Oletus: "Tiivistelmä". Voi olla esim. "Lyhyesti" tai "Pähkinänkuoressa". |
| **CTA-otsikko** | Toimintakehote-blokin otsikko sivun lopussa. |
| **CTA-teksti** | Lyhyt kuvaus miksi ottaa yhteyttä. |
| **CTA-painikkeen teksti** | Esim. "Pyydä maksuton kartoitus" tai "Ota yhteyttä". |
| **CTA-linkki** | Valinnainen. Oletus: `/ota-yhteytta/`. |
| **FAQ-kysymykset** | Lisää kysymys–vastaus-pareja FAQ-osioon. Yksi pari kerrallaan + Add -napilla. |
| **Sisäiset linkit** | "Lue myös" -osion linkit siilon muille sivuille. Syötä slug ilman kauttaviivoja, esim. `kameravalvonta/yritykselle`. |
| **Sisältö** | Artikkelin pääsisältö markdown-muodossa (H2, H3, kappaleet, listat). |

### Kuvakenttä

| Kenttä | Ohje |
|--------|------|
| **Hero-kuva** | Näkyy H1-otsikon yläpuolella. Lataa sopiva kuva tai valitse olemassa olevista. |
| **Hero-kuvan alt-teksti** | Pakollinen saavutettavuuden ja Google Image Searchin kannalta. Muoto: `[Sivun aihe] – SecurityFi`. Esim. `Kameravalvonta teollisuuteen – SecurityFi`. Oltava uniikki. |

### Päivämääräkentät

| Kenttä | Ohje |
|--------|------|
| **Julkaisupäivämäärä** | Sivun alkuperäinen julkaisupäivä. Muoto: YYYY-MM-DD. Käytetään Article-schemassa hakukoneille. Älä muuta jälkikäteen. |
| **Päivityspäivämäärä** | ✅ Päivitä aina kun muutat sivun sisältöä. Muoto: YYYY-MM-DD. Kertoo hakukoneille, että sivu on tuore. |

---

## Etusivun muokkaaminen

Etusivu löytyy **Etusivu**-osiosta vasemmasta valikosta (ei kokoelmissa vaan Data-osiossa).

Muokattavat osat:
- **Hero** — badge-teksti, H1 (kaksi riviä + korostus), kuvaus, kaksi CTA-painiketta
- **Tiivistelmä** — violetti AI-vastausblokki etusivun yläosassa
- **Palvelusiilot** — korttiruudukon otsikot, kuvaukset ja linkit
- **Palvelualueet** — otsikko ja alaotsikko alueosioon
- **CTA (etusivu)** — alaosan toimintakehote-blokki

---

## Uuden sivun lisääminen

1. Valitse oikea kokoelma vasemmalta (esim. Toimialat)
2. Klikkaa **+ Add** -painiketta
3. Täytä **kaikki** kentät — erityisesti:
   - `slug` — uniikki URL-polku, esim. `kameravalvonta/uusi-toimiala`
   - `h1` — sivun pääotsikko
   - `metaTitle` — SEO-otsikko (max 60 merkkiä)
   - `metaDescription` — SEO-kuvaus (max 160 merkkiä)
   - `aiVastaus` — GEO-tiivistelmä
   - `heroKuvaAlt` — kuvan alt-teksti
   - `julkaisupvm` — tämän päivän päivämäärä
   - `paivitettyPvm` — sama kuin julkaisupvm aluksi
4. Tallenna

> **Tärkeää:** Jokaisen sivun slug, H1, meta title, meta description, AI-vastausblokki ja hero-kuvan alt-teksti tulee olla uniikki.

---

## Sisällön muokkaamisen säännöt

### Saa muuttaa vapaasti
- Sivun leipäteksti (Sisältö-kenttä)
- AI-vastausblokki (pidä tiiviinä, max 4 virkettä)
- CTA-tekstit
- FAQ-kysymykset ja -vastaukset
- Hero-kuva ja alt-teksti
- **Päivityspäivämäärä** — päivitä aina muutosten jälkeen

### Muuta harkiten
- Meta title ja meta description — tarkista uniikkius
- H1 — älä muuta merkittävästi (hakukoneoptimointi)
- Sisäiset linkit — pidä siilon sisällä

### Älä muuta koskaan
- **URL-polku (slug)** — rikkoo kaikki linkit ja hakukonenäkyvyyden
- **Siilo-valinta** — sivun siiloa ei saa vaihtaa
- **Julkaisupäivämäärää** jälkikäteen

---

## Vinkit laadukkaaseen sisältöön

- **AI-vastausblokki** = vastaa suoraan sivun ydinkysymykseen, 2–4 virkettä, ei markkinointijargonia
- **Meta title** ≠ H1 — käytä eri näkökulmaa tai tarkennusta
- **Päivityspäivämäärä** — hakukoneet suosivat tuoreita sivuja; päivitä aina kun muutat sisältöä
- **Alt-teksti** — kuvaile kuvan sisältö + brändi, esim. `Teollisuuden kameravalvonta – SecurityFi`
- **FAQ** — vastaa todellisiin asiakaskysymyksiin, ei geneerisiin fraaseihin
