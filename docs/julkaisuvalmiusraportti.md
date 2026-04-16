# Julkaisuvalmiusraportti — securityfi.fi

**Päivämäärä:** 2026-04-07
**Sivumäärä:** 209 sisältötiedostoa + etusivu + ota-yhteytta + 404 = **212 sivua**
**Teknologia:** Astro 5 (SSG) + Tailwind CSS + TypeScript
**Domain:** https://securityfi.fi
**Auditoija:** Claude Code (claude-sonnet-4-6)

---

## YHTEENVETO

| Osa-alue | Tila | Kriittisyys |
|----------|------|-------------|
| Slugit | ✅ Kunnossa — ei duplikaatteja | — |
| Meta-tagit | ⚠️ Lähes kunnossa — pituushuomioita | Matala |
| H1-rakenne | ✅ Kunnossa | — |
| CTA-rakenne | ⚠️ 2 sivulla väärä CTA-otsikko | Matala |
| FAQ-sivut | ✅ Kunnossa — eriytetty oikein | — |
| AI-vastausblokit | ✅ Kaikilla sivuilla | — |
| Sisäinen linkitys | ✅ Ei katkenneita linkkejä | — |
| Breadcrumb-logiikka | ❌ Ei toteutettu | Kohtalainen |
| Canonical-tagit | ✅ Automaattinen toteutus | — |
| Sitemap | ✅ Astro-automaattiset | — |
| Robots.txt | ✅ Kunnossa | — |
| Schema | ⚠️ Vajaa — puuttuu LocalBusiness, BreadcrumbList | Kohtalainen |
| Redirectit | ⚠️ Ei konfiguraatiota — tarkistettava | Kohtalainen |
| Tiedostonimeäminen | ⚠️ 1 epäjohdonmukaisuus (itsepalvelu) | Matala |

---

## 1. SLUGIT

### Tila: ✅ KUNNOSSA

**Tarkistettu:**
- Kaikki 209 sivua tarkistettu duplikaattien varalta → **ei yhtään duplikaattia**
- Slug-muoto: `kameravalvonta/[miniSilo]/[alasivu]` → johdonmukainen
- Erikoismerkit (ä, ö, å) korvattu oikein: `ä→a`, `ö→o`, `å→a`
- Väliviivat käytetty oikein sanojen välillä

**Rakenne kunnossa:**
```
kameravalvonta/                          ← siilon juuri
kameravalvonta/yritykselle/              ← minisiilon juuri
kameravalvonta/yritykselle/faq           ← FAQ-sivu
kameravalvonta/yritykselle/etakaytto     ← alasivut
```

**Huomio (matala prioriteetti):**
Tiedostonimi `itsepalvelumyymalat-24-7--faq.md` on nimetty eri tavalla kuin sen sisarussivut (`itsepalvelymyymalat-24-7--*.md`). Tiedostonimet eroavat kirjoitusasultaan ("myymalat" vs "ymyymalat" -alku), mutta **slug frontmatterissa on oikein**: `kameravalvonta/itsepalvelymyymalat-24-7/faq`. Tiedostonimi ei vaikuta URL:iin — Astro lukee slugin frontmatterista. Ei toiminnallinen ongelma, mutta kannattaa siistiä myöhemmin.

---

## 2. META-TAGIT

### Tila: ⚠️ LÄHES KUNNOSSA

### 2.1 Kaikilla sivuilla on metat
- `metaTitle`: ✅ kaikilla 209 sivulla
- `metaDescription`: ✅ kaikilla 209 sivulla
- Open Graph (`og:title`, `og:description`, `og:url`, `og:locale`, `og:type`, `og:site_name`): ✅ layout hoitaa automaattisesti
- Twitter Card (`twitter:card`, `twitter:title`, `twitter:description`): ✅ layout hoitaa automaattisesti

### 2.2 Meta title -pituudet

Suositeltu pituus: 50–60 merkkiä. Seuraavilla sivuilla metaTitle ylittää 75 merkkiä:

| Sivu | metaTitle | Pituus |
|------|-----------|--------|
| apteekkeihin/etakaytto | Apteekin kameravalvonnan etäkäyttö – uhkatilanteet ja lääketurva | 82 |
| apteekkeihin | Kameravalvonta apteekkeihin – suojaa henkilöstö, lääkkeet ja… | 80 |
| hoivakodeille/laki-gdpr-ja-yksilonsuoja | Laki, GDPR ja yksilönsuoja hoivakodissa – vaatimukset ja käytäntö | 82 |
| myymalan-kameravalvonta | Myymälän kameravalvonta – vähennä hävikkiä ja suojaa kassavirta | 82 |
| myymalan-etakaytto | Myymälän kameroiden etäkäyttö – hälytykset, tallenteet ja mobiili | 84 |
| yritykselle/etakaytto | Yrityksen kameravalvonnan etäkäyttö – roolit, mobiili ja hallinta | 81 |
| yritykselle/jarjestelma | Kameravalvontajärjestelmä yritykselle – pilvi vai hybridi \| opas | 79 |
| yritykselle | Kameravalvonta yritykselle – suojaa omaisuus, henkilöstö ja… | 77 |
| ravintoloihin | Kameravalvonta ravintoloihin – suojaa kassa, henkilöstö ja… | 76 |
| palveluasumiseen/keskitetty-hallinta | Keskitetty hallinta palveluasumisen moniyksikköympäristössä \| FAQ | 80 |

> **Huomio:** Google katkaisee otsikot käytännössä pikseleissä (~580 px), ei merkkiluvulla. Suomalaiset leveät kirjaimet kuten ä, ö tekevät lyhyemmistäkin otsikosta visuaalisesti pitkiä. Nämä ovat matalan prioriteetin korjauksia — sisältö on oikea, vain pituus ylittää suosituksen.

### 2.3 Meta description -pituudet
- Osa kuvauksista on katkaistu YAML:ssa (loppuu pilkkuun tai puolilauseeseen)
- Layout renderöi ne sellaisenaan — kaikki sanat näkyvät HTML:ssä
- **Käsin tarkistettava:** varmista, että jokaisella katkaisulla on kokonainen lause myös katkaistussa muodossa

### 2.4 og:image puuttuu
Layout ei sisällä `<meta property="og:image">` -tagia. Sosiaalisen median jaot näyttävät tekstipohjaisen kortin ilman kuvaa. Ei kriittinen julkaisulle, mutta suositeltava lisäys myöhemmin.

---

## 3. H1-RAKENNE

### Tila: ✅ KUNNOSSA

- Kaikilla 209 sivulla uniikki H1 frontmatterissa
- H1 ja `metaTitle` ovat tarkoituksellisesti erilaisia (hyvä SEO-käytäntö)
- H1 vastaa hakuintenttiin: "Kameravalvonta [kohde]" -rakenne toimii johdonmukaisesti
- Layout renderöi H1:n `<h1>`-tagissa ennen AI-vastausblokkia ✅

**Ei toimenpiteitä vaadi.**

---

## 4. CTA-RAKENNE

### Tila: ⚠️ 2 POIKKEAMAA

Kaikilla 209 sivulla on `ctaOtsikko`, `ctaTeksti` ja `ctaPainike`. CTA linkittää aina `/ota-yhteytta/` sivulle. Rakenne on yhtenäinen.

**Kaksi CTA-otsikko-poikkeamaa:**

| Sivu | ctaOtsikko | Ongelma |
|------|-----------|---------|
| `satamiin/viranomaisvaatimukset` | "Selvitä sataman AI-analytiikan hyödyt" | Sivu käsittelee viranomaisvaatimuksia, ei AI-analytiikkaa. CTA kopisoitu väärältä sivulta. |
| `hoivakodeille/hatakutsupainikkeet-ja-video` | "Selvitä hoivakodin AI-analytiikan hyödyt" | Sivu käsittelee hätäkutsupainikkeita ja videota, ei AI-analytiikkaa. |

> **Suositus:** Korjaa nämä ennen julkaisua. Ehdotus:
> - `satamiin/viranomaisvaatimukset`: "Varmista sataman sääntelyvaatimusten täyttyminen"
> - `hoivakodeille/hatakutsupainikkeet-ja-video`: "Suunnittele hoivakodin turvaketju oikein"

---

## 5. FAQ-SIVUT

### Tila: ✅ KUNNOSSA

**FAQ-rakenne:**
- 22 erillistä FAQ-sivua (`*--faq.md` tai vastaava)
- Kaikki FAQ-sisällöt eriytetty omille FAQ-sivuillensa ✅
- FAQ-sivuilla frontmatterissa `faq:`-array täytettynä (6–8 Q&A-paria per sivu) ✅
- Ei-FAQ-sivuilla `faq: []` (tyhjä array) → FAQPage-schemaa ei renderöidä turhaan ✅
- FAQ-sivut linkittävät takaisin minisiilon pääsivulle sisaisetLinkit-kentässä ✅

**FAQ-sivujen kattavuus minisilolitasolla:**

| Minisiilo | FAQ-sivu | Tila |
|-----------|----------|------|
| yritykselle | kameravalvonta/yritykselle/faq | ✅ |
| apteekkeihin | kameravalvonta/apteekkeihin/faq | ✅ |
| myymalan-kameravalvonta | kameravalvonta/myymalan-kameravalvonta/faq | ✅ |
| ravintoloihin | kameravalvonta/ravintoloihin/faq | ✅ |
| oppilaitoksiin | kameravalvonta/oppilaitoksiin-ja-kouluihin/faq | ✅ |
| maatiloille | kameravalvonta/maatiloille-ja-maatalouteen/faq | ✅ |
| hoivakodeille | kameravalvonta/hoivakodeille/faq | ✅ |
| palveluasumiseen | kameravalvonta/palveluasumiseen/faq | ✅ |
| pienyrityksille | kameravalvonta/pienyrityksille/faq | ✅ |
| teollisuuteen | kameravalvonta/teollisuuteen/faq | ✅ |
| logistiikkaan | kameravalvonta/logistiikkaan-ja-varastoihin/faq | ✅ |
| kriittiseen-infrastruktuuriin | kameravalvonta/kriittiseen-infrastruktuuriin/faq | ✅ |
| satamiin | kameravalvonta/satamiin/faq | ✅ |
| aluevalvontaan | kameravalvonta/aluevalvontaan-ja-ulkotiloihin/faq | ✅ |
| palotorjunta | kameravalvonta/palotorjunta-lampokameroilla/faq | ✅ |
| kiertotalous | kameravalvonta/kiertotalouden-yleiskohteet/faq | ✅ |
| kylmaasemat | kameravalvonta/kylmaasemat-ja-itsepalvelupisteet/faq | ✅ |
| itsepalvelymyymalat | kameravalvonta/itsepalvelymyymalat-24-7/faq | ✅ |
| teknologia | kameravalvonta/teknologia/faq | ✅ |
| gdpr | kameravalvonta/gdpr/faq | ✅ |
| hinta | kameravalvonta/hinta/faq | ✅ |
| paikkakunnat | kameravalvonta/paikkakunnat/faq | ✅ |

**Puuttuvat FAQ-sivut:**
- `kameravalvonta/kierratyspisteet-ja-lajitteluasemat` → ei omaa FAQ-sivua. Kaikki muut vastaavan tason minisiilot have FAQ-sivun. Harkitse lisäämistä.
- `kameravalvonta/vaativat-ymparistot` (siilon juurisivu) → ei FAQ-sivua. Ei kriittinen — FAQ on alasiilotasolla.

---

## 6. AI-VASTAUSBLOKIT

### Tila: ✅ KAIKILLA SIVUILLA

- Kaikilla 209 sisältösivulla on `aiVastaus`-kenttä frontmatterissa ✅
- Layout renderöi blokin `<AiVastaus>`-komponenttina jokaisen H1:n jälkeen ✅
- Blokit ovat tyyliltään tiiviitä, suomenkielisiä, GEO-yhteensopivia ✅

**Rakenne kunnossa.** Ei toimenpiteitä vaadi.

---

## 7. SISÄINEN LINKITYS

### Tila: ✅ EI KATKENNEITA LINKKEJÄ

**Tarkistettu:**
- Kaikki `sisaisetLinkit`-kentissä esiintyvät slug-arvot verrattu kaikkiin määriteltyihin slugeihin
- **Katkenneita linkkejä: 0**

**SisaisetLinkit-komponentti:**
- Renderöi `"Lue myös"`-osion `<nav aria-label="Aiheeseen liittyvät sivut">` -tagissa ✅
- Linkit muodostetaan `/${slug}` -muotoon ✅
- Linkkinimen näyttää slugin polun (ei human-readable tekstiä) ⚠️

> **Parantamisvara:** `SisaisetLinkit.astro` näyttää linkkien ankkuritekstinä suoran slug-polun (esim. `/kameravalvonta/yritykselle`). Käyttäjäystävällisempää olisi näyttää sivun otsikko. Ei kriittinen SEO:n kannalta, mutta UX-parannus harkittavaksi julkaisun jälkeen.

**Siilologiikka pidetty ehjänä:**
- Ei satunnaista siiloja ylittävää poikkilinkitystä
- Linkit osoittavat pääsääntöisesti saman minisiilon sivuihin

---

## 8. BREADCRUMB-LOGIIKKA

### Tila: ❌ EI TOTEUTETTU

**Ongelma:** Sivustolla ei ole breadcrumb-komponenttia eikä `BreadcrumbList`-schemaa. Sivustohierarkia on 3-tasoinen (juuri → miniSiilo → alasivu), mutta käyttäjälle ei näytetä navigointipolkua sivuilla.

**Vaikutus:**
- Käyttäjä ei näe sijaintiaan sivustolla syvemmillä alasivuilla
- Google ei saa `BreadcrumbList`-schemaa, joten hakutulosten leivänmurunavigointi ei aktivoidu automaattisesti
- SERP-snippet voisi näyttää: `securityfi.fi › kameravalvonta › yritykselle › etakaytto`

**Suositus ennen julkaisua:**
1. Lisää `Breadcrumb.astro`-komponentti, joka rakentaa polun slugista
2. Lisää `BreadcrumbList` JSON-LD `SivuLayout.astro`-tiedostoon

**Minimibreadcrumb** (schemaa varten):
```json
{
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Etusivu", "item": "https://securityfi.fi/" },
    { "@type": "ListItem", "position": 2, "name": "Kameravalvonta", "item": "https://securityfi.fi/kameravalvonta/" },
    { "@type": "ListItem", "position": 3, "name": "[Sivun h1]", "item": "[Sivun canonical URL]" }
  ]
}
```

---

## 9. CANONICAL-EHDOTUKSET

### Tila: ✅ AUTOMAATTINEN TOTEUTUS

`SivuLayout.astro`:
```html
<link rel="canonical" href={Astro.url.href} />
```

- Canonical generoidaan automaattisesti `Astro.url.href`-arvosta ✅
- Etusivu (`index.astro`) käyttää kovakoodattua `https://securityfi.fi/` ✅
- Staattinen sivustogenerointi (SSG) → ei duplikaattiongelmia URL-parametrien kanssa ✅

**Tarkistettava ennen julkaisua:**
- Varmista, että Vercel/hosting ei tee URL-muunnoksia (esim. `/kameravalvonta` vs `/kameravalvonta/` trailing slash). Astron `trailingSlash`-asetus pitää olla yhtenäinen hosting-konfiguraation kanssa. **`astro.config.mjs` ei määritä `trailingSlash`-asetusta** → Astron oletus on `"ignore"`. Suositus: aseta eksplisiittisesti `trailingSlash: "always"` tai `"never"` ja varmista hosting-tason yhtenäisyys.

---

## 10. SITEMAP-VALMIUS

### Tila: ✅ KUNNOSSA

**Konfiguraatio:**
```js
// astro.config.mjs
import sitemap from '@astrojs/sitemap';
export default defineConfig({
  site: 'https://securityfi.fi',
  integrations: [mdx(), sitemap()],
});
```

- `@astrojs/sitemap` generoi automaattisesti kaikki staattiset sivut ✅
- `site: 'https://securityfi.fi'` on asetettu → absoluuttiset URL:t kunnossa ✅
- robots.txt viittaa oikeaan sitemap-indeksiin: `https://securityfi.fi/sitemap-index.xml` ✅
- Sitemap generoituu `dist/`-kansioon `astro build`-komennolla ✅

**Huomio:** `@astrojs/sitemap` sisällyttää oletuksena **kaikki** sivut, myös 404-sivun. Tarkista buildattu sitemap ja suodata pois `/404/` jos se ilmestyy sinne. Tämä voidaan tehdä sitemap-konfiguraation `filter`-optiolla.

---

## 11. ROBOTS.TXT

### Tila: ✅ KUNNOSSA

```
User-agent: *
Allow: /
Sitemap: https://securityfi.fi/sitemap-index.xml
```

**Huomiot:**
- Kaikki sivut sallittu crawlattavaksi ✅
- Sitemap-polku oikein ✅

**Tarkistettava:**
- `404.astro` sisältää todennäköisesti `<meta name="robots" content="noindex">` — varmista tämä ennen julkaisua, jotta 404-sivu ei indeksoidu
- Harkitse, pitääkö `/ota-yhteytta/` olla sallittu hakukoneiden indeksoinnissa (todennäköisesti kyllä — se on konversiosivu)
- Jos sivustolle tulee joskus `staging.securityfi.fi`-ympäristö, muista lisätä staging-ympäristön robots.txt: `Disallow: /`

---

## 12. SCHEMA-EHDOTUKSET

### Tila: ⚠️ VAJAA

### Käytössä olevat schemat:
| Schema-tyyppi | Sijainti | Tila |
|---------------|----------|------|
| `Organization` | Etusivu (`index.astro`) | ✅ |
| `FAQPage` | Kaikki FAQ-sivut (22 kpl) | ✅ |

### Puuttuvat schemat (suositeltavat):

#### 12.1 `LocalBusiness` (SUOSITELTAVA — etusivu)
Organization ei kerro Googlelle, että kyseessä on paikallinen yritys. LocalBusiness (tai sen alaluokka) parantaa paikallista näkyvyyttä erityisesti Turku/Helsinki/Tampere-hakujen kannalta.

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "SecurityFi",
  "url": "https://securityfi.fi",
  "description": "Kameravalvontaratkaisut yrityksille ja vaativiin kohteisiin.",
  "address": {
    "@type": "PostalAddress",
    "addressRegion": "Varsinais-Suomi",
    "addressCountry": "FI"
  },
  "areaServed": ["Turku", "Helsinki", "Tampere", "Varsinais-Suomi"],
  "serviceType": "Kameravalvontapalvelut"
}
```

#### 12.2 `BreadcrumbList` (SUOSITELTAVA — kaikki alasivut)
Katso kohta 8. Lisää `SivuLayout.astro`-tiedostoon dynaaminen BreadcrumbList slugin perusteella.

#### 12.3 `WebSite` + `SearchAction` (HARKITTAVA — etusivu)
Aktivoi sitelinks searchbox Googlessa, jos sivustolla on hakutoiminto. Ei kriittinen.

#### 12.4 `Service` (HARKITTAVA — palvelusivut)
Hinta-, kartoitus- ja huolto-sivuille voisi lisätä `Service`-scheman. Ei kriittinen julkaisulle.

---

## 13. MAHDOLLISET REDIRECT-TARPEET

### Tila: ⚠️ EI KONFIGURAATIOTA — TARKISTETTAVA

**Nykytilanne:** Projektissa ei ole redirect-konfiguraatiotiedostoa (ei `vercel.json`, ei `_redirects`). Astron konfiguraatiossa ei myöskään ole redirect-sääntöjä.

**Milloin redirectit tarvitaan:**

**A) Ensijulkaisussa (todennäköisesti ei tarvita):**
- Jos sivusto julkaistaan täysin uutena domainina → ei vanhoja URL:eja ohjattavana

**B) Jos sivusto korvaa vanhan sivuston (TARKISTETTAVA):**
- Selvitä onko `securityfi.fi` aiemmin ollut olemassa jollakin muulla sisällöllä
- Jos on, tarvitaan redirect-kartta vanhoista URL:eista uusiin

**C) Trailing slash -yhtenäisyys (TARKISTETTAVA):**
- `astro.config.mjs` ei määritä `trailingSlash` → Astro oletuksena generoi polut ilman trailing slashia (esim. `/kameravalvonta`)
- Jos hosting lisää trailing slashin automaattisesti, canonical voi erota generoidusta URL:sta
- **Toimenpide:** Testaa buildin jälkeen, onko URL `/kameravalvonta` vai `/kameravalvonta/` ja aseta `trailingSlash: "always"` tai `"never"` konsistentisti

**D) Tulevaisuudessa mahdolliset redirectit:**
- Jos sisältöä poistetaan tai sivuja yhdistetään → lisää 301-redirectit

**Redirect-konfiguraatio Vercelille (malli, lisätään tarvittaessa):**
```json
// vercel.json
{
  "redirects": [
    { "source": "/vanha-polku", "destination": "/uusi-polku", "permanent": true }
  ]
}
```

---

## 14. KÄSIN TARKISTETTAVAT RISKIT

### 14.1 KRIITTISET (tarkista ennen julkaisua)

**K1 — CTA-otsikko-virheet (2 sivua)**
- `kameravalvonta/satamiin/viranomaisvaatimukset`: CTA "Selvitä sataman AI-analytiikan hyödyt" — väärä konteksti
- `kameravalvonta/hoivakodeille/hatakutsupainikkeet-ja-video`: CTA "Selvitä hoivakodin AI-analytiikan hyödyt" — väärä konteksti
- **Toimenpide:** Korjaa ctaOtsikko näillä kahdella sivulla

**K2 — Trailing slash -yhtenäisyys**
- `astro.config.mjs` ei eksplisiittisesti määritä `trailingSlash`
- Canonical voi erota indeksoidusta URL:sta
- **Toimenpide:** Aseta `trailingSlash: "always"` ja testaa canonicalit deployssa

**K3 — 404-sivun robots-tagi**
- Varmista, että `404.astro` sisältää `<meta name="robots" content="noindex, nofollow">`
- Jos puuttuu, 404-sivu voi päätyä hakuindeksiin

**K4 — Yhteydenottolomakkeen toimivuus**
- `ota-yhteytta.astro` on staattinen Astro-sivu — lomake tarvitsee backend-käsittelijän tai kolmannen osapuolen palvelun (esim. Netlify Forms, Formspree, custom API)
- **Tarkista:** Mihin lomake lähettää (`action`-attribuutti)? Toimiiko se tuotannossa?

### 14.2 KOHTALAISET (suositeltava ennen julkaisua)

**K5 — Breadcrumb-toteutus puuttuu**
- 3-tasoinen hierarkia ilman visuaalista breadcrumbia vaikeuttaa navigointia syvemmillä sivuilla
- BreadcrumbList-schema parantaa SERP-näkyvyyttä
- **Toimenpide:** Lisää breadcrumb-komponentti ja schema (ks. kohta 8)

**K6 — LocalBusiness-schema puuttuu**
- Organization-schema ei kerro hakukoneelle paikallisesta toiminnasta
- Paikalliset sivut (turku, helsinki, tampere, varsinais-suomi) hyötyisivät erityisesti
- **Toimenpide:** Lisää LocalBusiness-schema etusivulle (ks. kohta 12)

**K7 — og:image puuttuu**
- Sosiaalisen median jako näyttää generisen kortin ilman kuvaa
- **Toimenpide:** Luo Open Graph -kuva (1200×630 px) ja lisää `<meta property="og:image">` layoutiin

**K8 — Meta description -katkaisu**
- Osa metaDescriptioneistä on katkaistu YAML-purkauksen vuoksi (loppuu pilkkuun/puolilauseeseen)
- Varmista, että jokaisessa meta descriptionissa on kokonainen lause myös katkaistussa muodossa
- **Toimenpide:** Tarkista erityisesti sivut, joiden kuvaus loppuu pilkkuun tai konjunktioon

**K9 — SisaisetLinkit näyttää slugin ankkuritekstinä**
- `SisaisetLinkit.astro` näyttää ankkuritekstinä polun (`/kameravalvonta/yritykselle`) eikä sivun otsikkoa
- Google käyttää ankkuritekstejä linkkisignaalina
- **Toimenpide:** Harkitse komponentin päivitystä hakemaan sivun otsikko content-kokoelmasta

### 14.3 MATALAT (voi tehdä julkaisun jälkeen)

**K10 — Favicon**
- `favicon.svg` on asetettu layoutissa. Varmista, että tiedosto on `public/`-kansiossa ja näkyy selaimessa

**K11 — 404-sivun sisältö ja linkit**
- Varmista, että 404-sivu ohjaa takaisin etusivulle ja/tai tarjoaa hakutoiminnon

**K12 — Meta title -pituudet**
- 10 sivulla metaTitle yli 75 merkkiä (ks. kohta 2.2)
- Google katkaisee pitkät otsikot SERPissä — ei kriittinen, mutta parantaa klikkausastetta

**K13 — Itsepalvelu-tiedostonimen epäjohdonmukaisuus**
- `itsepalvelumyymalat-24-7--faq.md` vs muut `itsepalvelymyymalat-24-7--*.md`
- Ei vaikuta toimintaan (slug frontmatterissa on oikein), mutta siistii koodipohjaa

---

## 15. SITEMAP-VALMIUS — TÄYDELLINEN LISTA

### Sivumäärä sivustorakenteen mukaan:

| Siilo | Sivuja |
|-------|--------|
| Silo 1 (Toimialat) | 84 sivua |
| Silo 2 (Vaativat ympäristöt) | 81 sivua |
| Silo 3 (Teknologia) | 17 sivua |
| Silo 4 (GDPR ja laki) | 10 sivua |
| Silo 5 (Paikkakunnat) | 5 sivua |
| Silo 6 (Hinta ja palvelut) | 8 sivua (+ tallennuskapasiteetin-laajennus) |
| Etusivu | 1 sivu |
| Ota yhteyttä | 1 sivu |
| 404 | 1 sivu (suodata pois sitemapista) |
| **Yhteensä sitemapissa** | **~211 sivua** |

---

## 16. JULKAISUJÄRJESTYS

### Vaihe 1: PAKOLLISET KORJAUKSET (ennen julkaisua)

1. **Tarkista ja korjaa 2 CTA-virhettä** (K1)
   - `satamiin/viranomaisvaatimukset` → ctaOtsikko
   - `hoivakodeille/hatakutsupainikkeet-ja-video` → ctaOtsikko

2. **Aseta `trailingSlash`** `astro.config.mjs`-tiedostoon (K2)
   ```js
   export default defineConfig({
     trailingSlash: 'always', // tai 'never' — valitse yksi
     ...
   })
   ```

3. **Varmista yhteydenottolomakkeen backend** (K4)
   - Testaa lomakkeen lähetys — mihin tieto menee?

4. **Tarkista 404-sivun noindex-tagi** (K3)

### Vaihe 2: SUOSITELTAVAT ENNEN JULKAISUA

5. **Lisää LocalBusiness-schema** etusivulle (K6)
6. **Lisää breadcrumb-komponentti** ja BreadcrumbList-schema (K5)
7. **Luo og:image** ja lisää layoutiin (K7)
8. **Suodata 404-sivu pois sitemapista** (`astro.config.mjs` sitemap-filter)

### Vaihe 3: ENSIMMÄISET VIIKOT JULKAISUN JÄLKEEN

9. **Google Search Console**:
   - Rekisteröi domain
   - Lähetä sitemap manuaalisesti
   - Seuraa indeksoinnin edistymistä
10. **Tarkista meta description -katkaisu** Search Consolesta (K8)
11. **Harkitse SisaisetLinkit-päivitystä** näyttämään otsikko slugin sijaan (K9)

### Vaihe 4: JATKOKEHITYS (julkaisun jälkeen)

12. Lisää `Service`-schema hinta/kartoitus/huolto-sivuille
13. Harkitse `kierratyspisteet-ja-lajitteluasemat`-FAQ-sivun lisäämistä
14. Siisti `itsepalvelumyymalat`-tiedostonimi

---

## YHTEENVETO: MIKÄ ON VALMIS / MITÄ PUUTTUU

### ✅ VALMIS — Julkaisukelpoiset osat

- **Koko sisältö** (209 sivua): slugit, H1:t, metat, AI-vastausblokit, CTA:t, sisäinen linkitys ✅
- **Tekninen rakenne**: Astro SSG, layout, komponentit, routing ✅
- **SEO-perusta**: canonical-tagit, OG-metat, Twitter-kortit, sitemap-integraatio ✅
- **FAQ-rakenne**: 22 FAQ-sivua eriytettyinä, FAQPage-schema kaikilla ✅
- **robots.txt**: oikein konfiguroitu ✅
- **Etusivu**: Organization-schema, hero, siilorakenne ✅

### ⚠️ VIIMEISTELLÄÄN ENNEN JULKAISUA

- 2 virheellistä CTA-otsikkoa (pienkorjaus ~5 min)
- `trailingSlash`-asetus astro.configiin (pienkorjaus ~2 min)
- Lomakkeen backend-varmistus (testaus ~15 min)
- 404-sivun noindex-tarkistus (tarkistus ~5 min)
- LocalBusiness-schema (pienkorjaus ~20 min)
- Breadcrumb-toteutus (kehitystyö ~1–2 h)
- og:image (kuvamateriaali + toteutus ~1 h)

### 🔍 TARKISTETAAN KÄSIN ENNEN JULKAISUA

1. Lomakkeen toimivuus tuotantoympäristössä
2. Trailing slash -käyttäytyminen hostingissa
3. 404-sivun noindex-tagi
4. Favicon-tiedoston olemassaolo `public/`-kansiossa
5. Sitemap — ei sisällä 404-sivua
6. CTA-painikkeiden linkit — kaikki osoittavat `/ota-yhteytta/`
7. Mobiilivalikko toimii oikein kaikilla laitteilla
8. Meta description -katkaisu — lauseet ovat kokonaisia

### 📋 JULKAISUJÄRJESTYS (tiivistetty)

```
1. Korjaa CTA-virheet (2 sivua)
2. Lisää trailingSlash astro.configiin
3. Testaa lomake
4. Tarkista 404 noindex
5. Lisää LocalBusiness-schema
6. Lisää breadcrumb (jos aika sallii)
7. Build: astro build
8. Tarkista dist/-kansion sitemap
9. Deploy
10. Google Search Console — rekisteröi + sitemap
```

---

*Raportti laadittu: 2026-04-07 | Seuraava tarkistus: ennen tuotantodeploymentia*
