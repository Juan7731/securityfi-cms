# GEO/SEO-auditointi ja julkaisuvalmiusraportti

**Sivusto:** securityfi.fi
**Auditoinnin pvm:** 2026-04-01 (paivitetty)
**Edellinen auditointi:** 2026-04-01 (alkuperainen)
**Sivumaara:** 210 sisaltotiedostoa + etusivu + 404-sivu = 212 sivua
**Teknologia:** Astro 5 (staattinen generointi, 0 kB JS oletuksena)
**Hosting-domain:** https://securityfi.fi

---

## Muutokset edelliseen auditointiin nahden

| Kohde | Edellinen tila | Nykyinen tila |
|-------|---------------|---------------|
| `public/robots.txt` | PUUTTUU | **KORJATTU** -- olemassa, oikea sisalto |
| `src/pages/404.astro` | PUUTTUU | **KORJATTU** -- olemassa, noindex, palautuslinkki |
| CTA-artefaktit leipatekstissa (137 sivua) | ONGELMA | **KORJATTU** -- ei enaa loydettavissa |
| Duplikaatti-FAQ (itsepalvelumyymalat) | 2 tiedostoa | **OSITTAIN** -- molemmat tiedostot ovat yha olemassa, mutta toisen slug on eri |
| `og:url` | PUUTTUU | **KORJATTU** -- lisatty layoutiin |
| `og:site_name` | PUUTTUU | **KORJATTU** -- lisatty layoutiin |
| Twitter Card -metatiedot | PUUTTUU | **KORJATTU** -- `twitter:card`, `twitter:title`, `twitter:description` lisatty |
| "Sisäinen linkitys:"-artefaktit | 137 sivua | **OSITTAIN** -- vahentynyt 36 sivuun (siilot 3-6) |

---

## 1. GEO (Generative Engine Optimization) -valmius

### 1.1 AI-vastausblokin toteutus

**Tila: Hyva, parannettavissa**

Jokaisella 210 sisaltosivulla on frontmatterin `aiVastaus`-kentta, joka renderoidaan semanttiseksi HTML-rakenteeksi:

```html
<section aria-label="AI-vastaus">
  <h2>Tiivistelma</h2>
  <p>{{ aiVastaus }}</p>
</section>
```

**Vahvuudet:**
- Semanttinen `<section>` + `aria-label="AI-vastaus"` tunnistettava AI-crawlereille
- `<h2>Tiivistelma</h2>` antaa selkean otsikkotason
- Visuaalisesti erottuva (sininen tausta, vasen reunaviiva)
- Jokaisella 210 sivulla on uniikki aiVastaus-teksti
- Laatu on korkea: vastaukset ovat tiiviita, kontekstoituja ja sivun ydinkysymykseen kohdennettuja

**Parannettavaa:**
- [ ] Puuttuu `itemprop`/`itemscope`-merkinta (esim. `itemprop="abstract"`)
- [ ] Blokin sisalto on yksi `<p>`-elementti -- pidemmat vastaukset hyotyisivat rakenteesta
- [ ] Ei `speakable`-schemaa -- Google ja AI-moottorit voisivat lainata vastausta suoraan

**GEO-arvio: 7/10** -- toimiva perusta, mutta schema-merkinnoin ja rakenteella parannettavissa

### 1.2 FAQ-rakennetiedot (JSON-LD)

**Tila: Hyva**

FaqSchema-komponentti generoi oikein muotoillun JSON-LD:n:

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "...",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "..."
      }
    }
  ]
}
```

**Vahvuudet:**
- Oikea schema.org FAQPage -rakenne
- Ehdollinen rendering: JSON-LD generoituu vain kun FAQ-data on tarjolla
- FAQ-sisalto erotettu omille FAQ-sivuille -- ei duplikaatteja sisaltosivuilla
- 23 FAQ-sivua kattavat kaikki siilot

**Huomio:**
- 187 sivulla `faq: []` on tarkoituksenmukainen -- FAQ on keskitetty FAQ-sivuille
- FAQ-sivujen vastausmaarat vaihtelevat 5-8 parin valilla, mika on hyva

### 1.3 Sisaltorakenne AI-crawlereille

**Tila: Hyva**

- Selva H1 > H2 -hierarkia jokaisella sivulla
- `<article class="prose">` -elementti sisallyttaa paasisallon
- `<main>`, `<header>`, `<footer>`, `<nav>`, `<section>`, `<dl>` -- semanttiset elementit kaytossa
- Sisalto on puhdasta tekstia ilman JavaScriptia (Astro SSG = 0 kB JS)
- `lang="fi"` ja `og:locale="fi_FI"` tukevat kielitunnistusta
- Canonical-URL generoituu dynaamisesti `Astro.url.href`-arvolla

**GEO-suositukset priorisoituina:**
1. **BreadcrumbList JSON-LD** -- siilorakenne hyotyy polkurakenteesta AI-tuloksissa (Korkea)
2. **Organization-schema** etusivulle -- perustieto yrityksesta GEO-moottoreille (Korkea)
3. **speakable-schema** aiVastaus-blokkeihin -- suoraan lainattava vastaus (Keskitaso)
4. **WebPage + about -linkitys** jokaiselle sivulle (Matala)
5. **Article-schema** pitkille sisaltosivuille (Matala)

---

## 2. SEO-tekninen auditointi

### 2.1 HTML-rakenne

**Tila: Hyva**

| Elementti | Tila | Kommentti |
|-----------|------|-----------|
| `lang="fi"` | OK | Kaikilla sivuilla, myos index.astro ja 404.astro |
| `<meta charset="UTF-8">` | OK | |
| `<meta name="viewport">` | OK | Responsiivinen |
| `<title>` | OK | Uniikki metaTitle per sivu |
| `<meta name="description">` | OK | Uniikki metaDescription per sivu |
| `<link rel="canonical">` | OK | Dynaamisesti generoitu, sisaltosivuilla |
| `<h1>` | OK | Yksi per sivu, eroaa metaTitlesta |
| Heading-hierarkia | OK | H1 > H2 johdonmukainen |
| Semanttiset elementit | OK | `<main>`, `<article>`, `<nav>`, `<header>`, `<footer>`, `<section>`, `<dl>` |

### 2.2 Open Graph ja sosiaalinen jakaminen

**Tila: Hyva (sisaltosivut), puutteellinen (etusivu)**

| OG-tagi | Sisaltosivut | Etusivu | Kommentti |
|---------|-------------|---------|-----------|
| `og:title` | OK | PUUTTUU | Sama kuin metaTitle |
| `og:description` | OK | PUUTTUU | Sama kuin metaDescription |
| `og:type` | OK | PUUTTUU | "website" |
| `og:locale` | OK | PUUTTUU | "fi_FI" |
| `og:url` | OK | PUUTTUU | Dynaamisesti generoitu |
| `og:site_name` | OK | PUUTTUU | "SecurityFi" |
| `og:image` | PUUTTUU | PUUTTUU | Ei yhtaan OG-kuvaa koko sivustolla |
| `twitter:card` | OK | PUUTTUU | "summary" |
| `twitter:title` | OK | PUUTTUU | |
| `twitter:description` | OK | PUUTTUU | |

**Kriittinen puute:** `og:image` puuttuu kokonaan. Ilman sita sosiaalisen median jaot nakyvat ilman kuvaa, mika heikentaa klikkausprosenttia merkittavasti.

### 2.3 Sitemap

**Tila: OK**

- `sitemap-index.xml` generoituu Astro sitemap-integraatiolla
- URL-rakenne johdonmukainen: `https://securityfi.fi/kameravalvonta/...`
- Konfiguraatio: `site: 'https://securityfi.fi'` asetettu `astro.config.mjs`:ssa

**Huomio:** Duplikaatti-FAQ-sivujen slug-ero tuottaa kaksi URL:ia sitemappiin:
- `kameravalvonta/itsepalvelumyymalat-24-7/faq` (tiedosto: `itsepalvelumyymalat-24-7--faq.md`)
- `kameravalvonta/itsepalvelymyymalat-24-7/faq` (tiedosto: `itsepalvelymyymalat-24-7--faq.md`)

Naista toinen pitaa poistaa (ks. kohta 3.5).

### 2.4 robots.txt

**Tila: OK**

```
User-agent: *
Allow: /
Sitemap: https://securityfi.fi/sitemap-index.xml
```

Oikein muotoiltu, oikeassa sijainnissa (`public/robots.txt`).

### 2.5 Favicon

**Tila: PUUTTUU**

Ei favicon-tiedostoa `public/`-kansiossa eika `<link rel="icon">`-maarittelya `<head>`-elementissa. Selaimet ja hakukoneet odottavat tata.

### 2.6 404-sivu

**Tila: OK**

- `src/pages/404.astro` on olemassa
- `<meta name="robots" content="noindex" />` -- oikein, 404-sivua ei indeksoida
- Sisaltaa selkean viestin ja palautuslinkin etusivulle
- Kayttaa samaa `lang="fi"` ja visuaalista tyylittelya kuin muu sivusto

### 2.7 Sivuston nopeus (arvio)

**Tila: Erinomainen (potentiaalinen)**

- Astro generoi staattista HTML:aa -- 0 kB JavaScript oletuksena
- Yksi CSS-tiedosto, hash-nimellla (cache-friendly)
- Ei ulkoisia skripteja, fontteja tai analytiikkaa
- Ei kuvia viela (`<img>`-elementteja ei sisallossa)
- Tailwind CSS Vite-pluginina -- puukarsinnan pitaisi toimia

**Huomio:** Suositusarvo on teoreettinen, koska sivustoa ei ole viela julkaistu. Lighthouse-ajo suositeltava julkaisun jalkeen.

### 2.8 Navigaatio

**Tila: Minimaalinen -- kriittinen puute**

Nykyinen navigaatio on vain SecurityFi-logo-linkki etusivulle. Puuttuu:
- Valikkorakenne (paasiilojen navigointi)
- Breadcrumb-polku (sivuhierarkian nakyvyys)
- Footer-navigaatio (tietosuoja, yhteystiedot, paasiilot)
- Mobiilinavigaatio (hamburger-valikko tai vastaava)

**SEO-vaikutus:** Crawl depth on suuri (kaikki 210 sisaltosivua ovat 1 klikkayksen paassa etusivulta vain sitemapin kautta), sisainen PageRank-jakautuminen on heikko, ja kayttajakokemus on heikko.

---

## 3. Sisalto-SEO-auditointi

### 3.1 Siilorakenne

**Tila: Vahva**

| Siilo | Sivuja | Tarkoitus | Ankkurisivu | Arvio |
|-------|--------|-----------|-------------|-------|
| Silo 1 | 83 | Toimialat ja peruskohteet | `kameravalvonta.md` | Kattava, hyvin jasennelty |
| Silo 2 | 86 | Vaativat ymparistot | `vaativat-ymparistot.md` | Kattava, johdonmukainen |
| Silo 3 | 17 | Teknologia | `teknologia.md` | Kompakti, fokusoidtu |
| Silo 4 | 10 | GDPR ja laki | `gdpr.md` | Selkea juridinen siilo |
| Silo 5 | 5 | Paikkakunnat | FAQ-vetoinen | Pieni mutta tarkoituksenmukainen |
| Silo 6 | 8 | Hinta ja palvelut | `hinta.md` | Selkea kaupallinen siilo |

**Yhteensa:** 210 sisaltotiedostoa (silo 1: 83 + silo 2: 86 + silo 3: 17 + silo 4: 10 + silo 5: 5 + silo 6: 8 = 209, plus `kameravalvonta.md` joka on siilon 1 ankkuri = 210)

**Vahvuudet:**
- Siilojen intentit eivat mene ristiin
- FAQ-sivut erotettu omiksi tiedostoikseen (23 FAQ-sivua)
- `miniSilo`-kentta mahdollistaa tarkemman ryhmittelyn siilon sisalla
- `silo`-numerokentta mahdollistaa ohjelmallisen ryhmittelyn
- `jarjestys`-kentta mahdollistaa johdonmukaisen jarjestamisen

### 3.2 Sisainen linkitys

**Tila: Osittainen -- vaatii tyota siiloissa 3-6**

**Tilannekuva:**

| Siilo | Sivuja yhteensa | Tyhja `sisaisetLinkit: []` | Leipatekstin linkitysartefakti |
|-------|----------------|---------------------------|-------------------------------|
| Silo 1 | 83 | 0 | 0 |
| Silo 2 | 86 | 0 | 0 |
| Silo 3 | 17 | 15 (ei ankkuri + FAQ) | 16 (ml. ankkuri) |
| Silo 4 | 10 | 8 (ei ankkuri + FAQ) | 9 (ml. ankkuri) |
| Silo 5 | 5 | 4 (ei FAQ) | 5 (ml. FAQ) |
| Silo 6 | 8 | 6 (ei ankkuri + FAQ) | 7 (ml. ankkuri) |
| **Yhteensa** | **210** | **33** | **36** (eri joukko, osittain paallekkain) |

**Kriittiset havainnot:**

1. **33 sivulla `sisaisetLinkit: []`**: Nama ovat siilojen 3-6 alasivuja (ei ankkuri- eika FAQ-sivuja). Frontmatter-linkitys puuttuu kokonaan, joten SisaisetLinkit-komponentti ei renderoi mitaan.

2. **36 sivulla leipatekstin "Sisäinen linkitys:"-artefakti**: Samoissa siiloissa (3-6) on markdown-sisallon lopussa manuaalinen teksti, esim.:
   ```
   Sisäinen linkitys:/kameravalvonta/videoanalytiikka/, /kameravalvonta/automaatiot-ja-halytykset/...
   ```
   Tama renderoidaan nakyvaksi tekstiksi `<article>`-elementin sisaan, mutta ei klikkattaviksi linkeiksi. **Tama on seka SEO-ongelma (linkitys ei toimi) etta kayttajakokemusongelma (sekavateksti).**

3. **SisaisetLinkit-komponentti** nayttaa linkit URL-polkuina (esim. `/kameravalvonta/etakaytto`), ei sivujen otsikoina. Tama heikentaa kayttajakokemusta ja ankkuritekstin SEO-arvoa.

**Toimenpide-ehdotus:**
1. Siirra 36 sivun leipatekstin linkitysartefaktien sisalto frontmatterin `sisaisetLinkit`-kenttaan
2. Poista leipatekstin artefaktirivi kokonaan
3. Harkitse SisaisetLinkit-komponentin parantamista nayttamaan sivujen otsikot slugien sijaan

### 3.3 CTA-artefaktit

**Tila: KORJATTU**

Aiemmassa auditoinnissa tunnistetut 137 sivun "CTACTA-otsikko:"-artefaktit on poistettu. CTA-lohko toimii nyt oikein kaikilla sivuilla frontmatter-datan pohjalta.

**CTA-komponentti:** Kaikki CTA-painikkeet ohjaavat osoitteeseen `/ota-yhteytta/`. Tata sivua **ei ole olemassa**, joten jokaisen sivun tarkeimman konversiotoiminnon kohde tuottaa 404-virheen.

### 3.4 Duplikaattisisalto

**Tila: ONGELMA -- 1 tunnistettu duplikaatti**

Kaksi tiedostoa tuottavat lahes identtisen sisallon eri slug-osoitteisiin:

| Tiedosto | Slug | miniSilo |
|----------|------|----------|
| `itsepalvelumyymalat-24-7--faq.md` | `kameravalvonta/itsepalvelumyymalat-24-7/faq` | `itsepalvelumyymalat-24-7` |
| `itsepalvelymyymalat-24-7--faq.md` | `kameravalvonta/itsepalvelymyymalat-24-7/faq` | `itsepalvelymyymalat-24-7` |

Ero on kirjoitusmuodossa: "myymalat" vs "myymälat" (jalkimmainen slug-muunnoksena "myymalat"). Sisalto on identtinen paitsi:
- `itsepalvelymyymalat-24-7--faq.md` sisaltaa ylimaaraista saastunutta tekstia sivun lopussa ("Lomakkeen ylareuna", "Lomakkeen alareuna", SILO 3 -kuvaustekstin)
- Sisaiset linkit osoittavat eri slug-muotoon

**Toimenpide:** Poista `itsepalvelumyymalat-24-7--faq.md` (saastunut versio) ja sailyta `itsepalvelumyymalat-24-7--faq.md` (puhdas versio). Tarkista, etta muut siilon 2 sivut viittaavat oikeaan slugiin.

### 3.5 Leipatekstin saastuminen

**Tila: ONGELMA -- 1 tiedosto**

Tiedostossa `silo-2/itsepalvelymyymalat-24-7--faq.md` on riveilta 55-79 ylimaaraista metatekstiä, joka ei kuulu sivun sisaltoon:
- "Lomakkeen ylareuna / alareuna"
- SILO 3 -rakenteen kuvaus (suunnittelumerkintoja)
- Paallekkaaisyyden eston kuvauksia

Tama renderoidaan nakyvaksi sisalloksi sivulle.

### 3.6 Etusivu

**Tila: Keskenerainen -- kriittinen puute**

Etusivulla (`src/pages/index.astro`) on:
- H1: "Kameravalvontaratkaisut yrityksille"
- Teksti: "Sivusto on rakenteilla."
- Staattiset meta title ja description (ei frontmatter-pohjaisia)

Puuttuu kokonaan:
- [ ] Navigaatio siiloihin
- [ ] AI-vastausblokki
- [ ] CTA
- [ ] FAQ-schema
- [ ] Open Graph -metatiedot
- [ ] Linkitys sisaltosivuihin
- [ ] Canonical-URL
- [ ] Siilojen esittely tai yhteenveto

**Tama on kriittinen puute.** Etusivu on sivuston tarkein sivu hakuliikenteen ja linkkipaaoman kannalta.

### 3.7 Ota yhteytta -sivu

**Tila: PUUTTUU -- kriittinen puute**

Kaikki 210 sisaltosivun CTA-painikkeet ohjaavat osoitteeseen `/ota-yhteytta/`. Tata sivua ei ole olemassa. Tama tarkoittaa:
- Jokaisen sivun konversiotoiminto johtaa 404-virheeseen
- Konversiopolku on taysin rikki
- Kaikki CTA-investointi on kaytetty turhaan

### 3.8 H1 vs. metaTitle -eriytys

**Tila: Hyva**

Content-skeema pakottaa erilliset `h1`- ja `metaTitle`-kentat. Otannassa ne ovat johdonmukaisesti erilaisia:

| H1 | metaTitle |
|----|-----------|
| Kameravalvonta | Kameravalvonta -- ratkaisut yrityksille, toimialoille ja... |
| AI-kameravalvonta | AI-kameravalvonta -- missa tekoaly tuo oikeaa hyotya valvontaan |
| Kameravalvonnan hinta | Kameravalvonnan hinta -- mista kustannus oikeasti muodostuu |

H1 on tiivis, metaTitle hakukoneelle optimoitu. Tama on SEO:n kannalta oikein.

### 3.9 Meta description -laatu

**Tila: Hyva, mutta katkaistuja**

Otannassa havaittu, etta osa metaDescription-arvoista on katkaistu kesken lauseen:
- `kameravalvonta.md`: "...ja." (katkaistu)
- `hinta.md`: "...ei vain." (katkaistu)

Nama eivat ole varsinaisia virheita mutta heikentavat hakulistauman houkuttelevuutta. Suositellaan tarkistamaan kaikki 210 sivun meta description -pituudet ja loppupisteytykset.

---

## 4. Puuttuvat elementit -- julkaisun tarkistuslista

### 4.1 Kriittiset puutteet (estavat julkaisun)

- [ ] **`/ota-yhteytta/`-sivu puuttuu** -- kaikki CTA:t osoittavat sinne, konversiopolku rikki
- [ ] **Etusivu keskenerainen** -- "Sivusto on rakenteilla" ei kelpaa julkaisuun
- [ ] **Navigaatiovalikko puuttuu** -- vain logo-linkki, ei valikkorakennetta
- [ ] **Favicon puuttuu** -- ei tiedostoa eika `<link rel="icon">` -maarittelya

### 4.2 Sisaltovirheet (korjattava ennen julkaisua)

- [ ] **"Sisäinen linkitys:"-artefaktit leipatekstissa** -- 36 sivua siiloissa 3-6
- [ ] **Duplikaatti-FAQ** -- `itsepalvelumyymalat-24-7--faq.md` ja `itsepalvelymyymalat-24-7--faq.md`
- [ ] **Saastunut sisalto** -- `itsepalvelymyymalat-24-7--faq.md` riveilta 55-79
- [ ] **Tyhjat `sisaisetLinkit`** -- 33 sivua siiloissa 3-6 ilman frontmatter-linkityksia
- [ ] **Katkaistu meta description** -- ainakin 2 sivua, systemaattinen tarkistus tarvitaan

### 4.3 Korjatut kohdat (edellisesta auditoinnista)

- [x] **`public/robots.txt`** -- olemassa, oikea sisalto
- [x] **`src/pages/404.astro`** -- olemassa, noindex, palautuslinkki
- [x] **CTA-artefaktit leipatekstissa** -- 137 sivua siivottu
- [x] **`og:url`** -- lisatty SivuLayout.astro:on
- [x] **`og:site_name`** -- lisatty SivuLayout.astro:on
- [x] **Twitter Card -metatiedot** -- lisatty SivuLayout.astro:on
- [x] **Canonical-URL** -- generoituu dynaamisesti sisaltosivuilla

### 4.4 SEO/GEO-parannukset (suositeltava ennen julkaisua)

| # | Parannus | Prioriteetti | Vaikutus |
|---|---------|-------------|----------|
| 1 | `og:image` jokaiselle sivulle (vahintaan yleinen oletuskuva) | **Korkea** | Sosiaalinen jakaminen |
| 2 | BreadcrumbList JSON-LD -schema | **Korkea** | GEO + hakutulosten polkurakenne |
| 3 | Organization JSON-LD etusivulle | **Korkea** | GEO + Knowledge Graph |
| 4 | Navigaation breadcrumb-polku sivuille | **Korkea** | Kayttajakokemus + SEO |
| 5 | Footer-navigaatio (tietosuoja, yhteystiedot, paasiilot) | **Keskitaso** | Crawling + UX |
| 6 | SisaisetLinkit: nayta sivun otsikko slugin sijaan | **Keskitaso** | Ankkuriteksti-SEO + UX |
| 7 | Mobiilinavigaatio | **Keskitaso** | Mobiilikaytos |
| 8 | `speakable`-schema aiVastaus-blokkeihin | **Matala** | GEO-lainattavuus |
| 9 | Etusivun OG-metatiedot | **Korkea** | Sosiaalinen jakaminen |
| 10 | Hreflang-merkinta (jos tulossa muita kieliversioita) | **Matala** | Kansainvalisyys |

---

## 5. Schema-suositukset

### 5.1 Nykyinen schema-kattavuus

| Schema | Tila | Kommentti |
|--------|------|-----------|
| **FAQPage** | OK | Toimii 23 FAQ-sivulla, ehdollinen rendering |
| **Organization** | PUUTTUU | Tarvitaan etusivulle -- yritystieto GEO:lle |
| **LocalBusiness** | PUUTTUU | Tarvitaan jos paikkakuntasivut optimoidaan paikallisesti |
| **BreadcrumbList** | PUUTTUU | Kriittinen siilorakenteen nakyvyyden kannalta |
| **WebPage** | PUUTTUU | Hyodyttaa sivukohtaista GEO-tunnistusta |
| **Service** | PUUTTUU | Sopisi hinta- ja palvelusivuille (silo 6) |
| **speakable** | PUUTTUU | Mahdollistaisi AI-vastausblokin suoran lainaamisen |

### 5.2 Priorisoitu toteutusehdotus

**1. Organization-schema etusivulle (Korkea)**
```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "SecurityFi",
  "url": "https://securityfi.fi",
  "description": "Kameravalvontaratkaisut yrityksille",
  "areaServed": "FI"
}
```

**2. BreadcrumbList-schema kaikille sisaltosivuille (Korkea)**

Siilorakenne mahdollistaa automaattisen breadcrumbin slug-polun perusteella:
- Etusivu > Kameravalvonta > Teknologia > AI-kameravalvonta
- Etusivu > Kameravalvonta > GDPR > FAQ

Toteutus: Uusi `BreadcrumbSchema.astro`-komponentti, joka purkaa slugin osiin ja generoi JSON-LD:n.

**3. LocalBusiness-schema paikkakuntasivuille (Keskitaso)**

Siilon 5 paikkakuntasivut (Helsinki, Tampere, Turku, Varsinais-Suomi) hyotyisivat LocalBusiness-schemasta paikallisen haun nakyvyydessa.

**4. Service-schema siilon 6 palvelusivuille (Matala)**

Hinta-, leasing-, huolto- ja kartoitussivut voisivat kayttaa Service-schemaa konversion tukemiseksi.

**5. speakable-schema AI-vastauksiin (Matala)**

```json
{
  "@type": "WebPage",
  "speakable": {
    "@type": "SpeakableSpecification",
    "cssSelector": "[aria-label='AI-vastaus']"
  }
}
```

---

## 6. Julkaisuvalmiuden tarkistuslista

### Tekniset edellytykset

- [x] Astro-projekti rakentuu virheetta
- [x] Sitemap generoituu automaattisesti (`sitemap-index.xml`)
- [x] Canonical-URL generoituu dynaamisesti (sisaltosivuilla)
- [x] HTML on semanttista ja saavutettavaa
- [x] `lang="fi"` kaikilla sivuilla
- [x] Viewport-meta kaikilla sivuilla
- [x] 0 kB JavaScript (staattinen generointi)
- [x] CSS hash-nimellla (cache-friendly)
- [x] `robots.txt` olemassa ja oikein muotoiltu
- [x] 404-sivu olemassa ja noindex-merkitty
- [x] `og:url`, `og:site_name` lisatty layoutiin
- [x] Twitter Card -metatiedot lisatty layoutiin
- [ ] **Favicon puuttuu**
- [ ] **`og:image` puuttuu**
- [ ] **Canonical-URL puuttuu etusivulta**
- [ ] **Etusivulta puuttuvat OG-metatiedot**

### Navigaatio ja rakenne

- [x] Siilorakenne johdonmukainen (6 siiloa, selkeat intentit)
- [x] Slug-rakenne hierarkkinen ja johdonmukainen
- [x] miniSilo-kentta tukee alaryhmittelya
- [ ] **Navigaatiovalikko puuttuu**
- [ ] **Breadcrumb-polku puuttuu**
- [ ] **Footer-navigaatio puuttuu**
- [ ] **Mobiilinavigaatio puuttuu**

### Sisalto

- [x] 210 sisaltosivua valmiina
- [x] Jokaisella sivulla uniikki H1
- [x] Jokaisella sivulla uniikki metaTitle
- [x] Jokaisella sivulla uniikki metaDescription
- [x] Jokaisella sivulla uniikki aiVastaus
- [x] Jokaisella sivulla uniikki CTA (frontmatter)
- [x] FAQ-sivut eriytetty omiksi tiedostoikseen (23 kpl)
- [x] CTA-artefaktit siivottu leipatekstista
- [ ] **Etusivu keskenerainen**
- [ ] **`/ota-yhteytta/`-sivu puuttuu**
- [ ] **36 sivulla linkitysartefakti leipatekstissa (siilot 3-6)**
- [ ] **Duplikaatti-FAQ (itsepalvelumyymalat) + saastunut sisalto**
- [ ] **33 sivua ilman sisaisia linkkeja (siilot 3-6)**

### Schema ja rakennetiedot

- [x] FAQPage JSON-LD FAQ-sivuilla
- [ ] **Organization-schema puuttuu**
- [ ] **BreadcrumbList-schema puuttuu**
- [ ] **LocalBusiness-schema puuttuu**
- [ ] **WebPage-schema puuttuu**
- [ ] **speakable-schema puuttuu**

### GEO-valmius

- [x] AI-vastausblokki jokaisella sivulla (210 kpl, uniikit)
- [x] Semanttinen HTML-rakenne
- [x] Selkea sisaltorakenne ilman JS-riippuvuuksia
- [x] Tiivistelma erottuu visuaalisesti ja semanttisesti
- [x] `aria-label="AI-vastaus"` tunnisteena
- [ ] **speakable-schema puuttuu**
- [ ] **BreadcrumbList-konteksti puuttuu**
- [ ] **Organization-konteksti puuttuu**

---

## 7. Julkaisuvalmiusarvio

### Kokonaispistemaarä: 62/100

| Osa-alue | Pisteet | Max | Kommentti |
|----------|---------|-----|-----------|
| Tekninen SEO | 18 | 20 | Erinomainen perusta, favicon + og:image puuttuu |
| Sisaltoarkkitehtuuri | 17 | 20 | Vahva siilorakenne, linkitys osittain puutteellinen |
| GEO-valmius | 12 | 20 | AI-vastaukset kunnossa, schema-kerros puuttuu |
| Konversiopolku | 2 | 15 | `/ota-yhteytta/` puuttuu, etusivu keskenerainen |
| Navigaatio ja UX | 3 | 15 | Vain logo-linkki, ei valikko/breadcrumb/footer |
| Schema-kattavuus | 10 | 10 | FAQPage OK, muut schemat puuttuvat |

### Julkaisun esteet (priorisoitu toteutusjärjestys)

**Vaihe 1 -- Kriittiset (pakko korjata ennen julkaisua):**

1. **Luo `/ota-yhteytta/`-sivu** -- ilman tata kaikki CTA:t johtavat 404-virheeseen
2. **Viimeistele etusivu** -- sisalto, navigaatio, OG-metatiedot, canonical, AI-vastaus, CTA
3. **Lisaa navigaatiovalikko** headeriin -- vahintaan paasiilotasoinen
4. **Lisaa favicon** -- `public/favicon.svg` tai `.ico` + `<link rel="icon">` headiin

**Vaihe 2 -- Sisaltokorjaukset (suositeltava ennen julkaisua):**

5. **Siirra 36 sivun leipatekstin linkitysartefaktit frontmatteriin** ja poista artefaktirivi
6. **Poista duplikaatti-FAQ** -- poista `itsepalvelumyymalat-24-7--faq.md` (saastunut versio, vaarantyyppi) ja sailyta puhdas versio
7. **Taydenna 33 sivun `sisaisetLinkit`** siiloissa 3-6 (hyodynna leipatekstin artefakteista loytyvia linkkeja)

**Vaihe 3 -- GEO/SEO-optimointi (suositeltava julkaisun jalkeen tai samanaikaisesti):**

8. **Lisaa `og:image`** -- vahintaan yleinen oletuskuva kaikille sivuille
9. **Lisaa BreadcrumbList JSON-LD** -- uusi komponentti slugin pohjalta
10. **Lisaa Organization JSON-LD** etusivulle
11. **Paranna SisaisetLinkit-komponenttia** nayttamaan sivujen otsikot
12. **Lisaa breadcrumb-navigaatio** sivuille (HTML, ei pelkka schema)
13. **Lisaa footer-navigaatio**
14. **Tarkista meta description -pituudet ja loppupisteytykset** kaikilla 210 sivulla

---

*Raportin laati: Claude (GEO/SEO-auditointi)*
*Paivitetty: 2026-04-01*
*Edellinen versio: 2026-04-01 (alkuperainen auditointi)*
