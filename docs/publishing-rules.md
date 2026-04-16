# Julkaisusäännöt — securityfi.fi

**Versio:** 1.0 | **Päivitetty:** 2026-04-07

---

## 1. JULKAISUN EDELLYTYKSET

Sivusto on valmis julkaistavaksi, kun **kaikki** pakolliset tarkistukset on tehty.

### 1.1 Pakolliset — ei julkaisua ilman näitä

- [ ] **Lomakkeen Web3Forms-avain** on asetettu (`PUBLIC_CONTACT_ACCESS_KEY` ympäristömuuttujana tai suoraan `ota-yhteytta.astro`:ssa)
- [ ] **`trailingSlash: 'always'`** on `astro.config.mjs`:ssa ✅ (lisätty 2026-04-07)
- [ ] **CTA-otsikot** oikeat kaikilla sivuilla ✅ (korjattu 2026-04-07, 2 sivua)
- [ ] **404-sivu `noindex`** -tagi varmistettu ✅ (on olemassa)
- [ ] **Favicon** `public/favicon.svg` olemassa
- [ ] **`astro build`** suoritetaan ilman virheitä

### 1.2 Suositeltavat ennen julkaisua

- [ ] **`og:image`** lisätty layoutiin (1200×630 px kuva `public/`-kansioon)
- [ ] **Google Search Console** -verifiointitiedosto `public/`-kansioon ennen buildia

---

## 2. BUILD-PROSESSI

```bash
# 1. Asenna riippuvuudet (jos ei asennettu)
npm install

# 2. Aja build
npm run build

# 3. Tarkista dist/-kansio
# - dist/sitemap-index.xml on olemassa
# - dist/sitemap-0.xml sisältää sivut (ei /404/)
# - dist/robots.txt on kopioitu public/-kansiosta

# 4. Testaa paikallisesti
npm run preview
```

---

## 3. SITEMAP-VARMISTUS

Buildin jälkeen tarkista `dist/sitemap-0.xml`:

```bash
# Laske sivujen määrä sitemapissa (pitäisi olla ~211)
grep -c "<loc>" dist/sitemap-0.xml

# Varmista ettei 404-sivu ole mukana
grep "404" dist/sitemap-0.xml
# → Ei tuloksia = OK

# Tarkista domain-etuliite
head -20 dist/sitemap-0.xml
# → Kaikkien URL:jen pitää alkaa https://securityfi.fi/
```

---

## 4. LOMAKKEEN BACKEND

Lomake käyttää **Web3Forms**-palvelua (https://web3forms.com) — ilmainen, ei backendiä tarvita.

### Käyttöönotto (kerran tehtävä)

1. Mene osoitteeseen **https://web3forms.com**
2. Syötä sähköpostiosoite, johon yhteydenotot haluat
3. Kopioi saatu **Access Key**
4. Aseta avain ympäristömuuttujaan:

```bash
# .env.local (paikallinen kehitys)
PUBLIC_CONTACT_ACCESS_KEY=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx

# Hosting-palvelu (esim. Vercel dashboard → Settings → Environment Variables)
PUBLIC_CONTACT_ACCESS_KEY=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
```

5. Avain kirjoitetaan myös suoraan `ota-yhteytta.astro`-tiedoston muuttujaan, jos ei haluta ympäristömuuttujaa:
```js
const accessKey = 'xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx';
```

### Lomakkeen toiminnallisuus (toteutettu)

- Lähetys tapahtuu JavaScriptillä fetch()-kutsuna Web3Forms API:iin
- Onnistuessa: lomake piilotetaan, vihreä onnistumisviesti näytetään
- Epäonnistuessa: punainen virheviesti, painike palautuu aktiiviseksi
- Lataustila: painike disabloituu lähetyksen ajaksi
- Honeypot-kenttä: suojaa botteja vastaan
- Fallback: jos JS ei toimi, lomake lähettää suoraan Web3Forms API:iin

---

## 5. GOOGLE SEARCH CONSOLE

### Ensijulkaisun jälkeen (heti)

1. **Verifioi domain** Search Consolessa
   - Suositeltu: DNS TXT -verifiointirekisteri
   - Vaihtoehto: HTML-tiedosto `public/`-kansioon (`google[KOODI].html`)

2. **Lähetä sitemap**
   - URL: `https://securityfi.fi/sitemap-index.xml`
   - Polku Search Consolessa: Sitemaps → Add a new sitemap

3. **Tarkista indeksointi 1–3 vrk:n kuluttua**
   - Coverage-raportti: kaikki sivut pitäisi löytyä tilasta "Valid"
   - Jos 404-sivu näkyy sitemapissa → tarkista sitemap-filter `astro.config.mjs`:ssa

4. **Seuraa ensimmäiset 2 viikkoa**
   - Performance-raportti: hakukyselyjen ilmestyminen
   - Coverage: mahdolliset crawl-virheet

---

## 6. DEPLOY-JÄRJESTYS

```
1.  Korjaa lomakkeen action-attribuutti
2.  Aseta NEXT_PUBLIC env-muuttujat (jos käytössä)
3.  git add . && git commit -m "julkaisuvalmis"
4.  git push origin main
5.  Odota hosting-buildin valmistumista
6.  Testaa tuotanto-URL:
    - Etusivu latautuu
    - Yksi sisältösivu (esim. /kameravalvonta/yritykselle/)
    - Lomake toimii
    - /404/ palauttaa 404-statuksen
    - /sitemap-index.xml latautuu
    - /robots.txt näkyy oikein
7.  Google Search Console: verifioi + sitemap
```

---

## 7. UUDEN SISÄLTÖSIVUN JULKAISUSÄÄNNÖT

Kun lisätään uusi sivu olemassa olevaan sivustoon:

### Pakollinen frontmatter-rakenne

```yaml
---
title: Sivun otsikko (title-tagi)
metaTitle: Uniikki meta title (max 60 merkkiä)
metaDescription: Uniikki meta description (max 155 merkkiä, kokonainen lause)
h1: Uniikki H1-otsikko (eri kuin metaTitle)
slug: kameravalvonta/[minisiilo]/[alasivu]
silo: [1-6]
jarjestys: [numero]
aiVastaus: >
  Tiivis vastaus sivun ydinkysymykseen. Yhden kappaleen tiivistelmä.
  GEO-yhteensopiva, ammatillinen, ei geneeristä AI-tekstiä.
ctaOtsikko: Sivun intentin mukainen CTA-otsikko
ctaTeksti: Lyhyt perustelu miksi ottaa yhteyttä tältä sivulta
ctaPainike: Toimintakehotus (esim. Pyydä kartoitus)
sisaisetLinkit:
  - kameravalvonta/[minisiilo]           # ← ankkurisivu, aina mukana
  - kameravalvonta/[minisiilo]/faq       # ← FAQ, aina mukana
  - kameravalvonta/[minisiilo]/[sisar1]  # ← relevantit sisarsivut
faq: []
miniSilo: [minisiilo-tunnus]
---
```

### Tarkistuslista uudelle sivulle

- [ ] `slug` on uniikki (tarkista: `grep -rh "^slug:" src/content/sivut | grep "[slug-arvo]"`)
- [ ] `metaTitle` on uniikki koko sivustossa
- [ ] `metaDescription` päättyy kokonaiseen lauseeseen
- [ ] `h1` eroaa `metaTitle`:stä
- [ ] `aiVastaus` on uniikki (ei kopio toiselta sivulta)
- [ ] `ctaOtsikko` vastaa sivun aihetta (ei geneerinen kopio)
- [ ] `sisaisetLinkit` sisältää ankkurisivun ja FAQ:n
- [ ] Ankkurisivun `sisaisetLinkit` on päivitetty sisältämään tämä uusi sivu
- [ ] Tiedostonimi noudattaa konventiota: `[minisiilo]--[alasivu].md`

---

## 8. SISÄLLÖN LAADUNVARMISTUS

### Mitä EI saa tehdä

- Kopioida aiVastaus-blokkia sivulta toiselle
- Käyttää samaa metaTitle-mallia usealla sivulla peräkkäin
- Lisätä FAQ-sisältöä muualle kuin FAQ-sivuille
- Poistaa olemassa olevia AI-vastausblokkeja
- Tehdä toimialasivuista geneerisiä teknologiasivuja tai päinvastoin
- Poistaa juridista varovaisuutta tai sääntelyviittauksia

### Tyyliohje

- Sävy: asiantunteva, suomalainen, ei markkinointikieli
- Lausepituus: keskilyhyt — ei liian pitkiä virkkeitä
- Sanasto: alan termit suomeksi, lyhennetyt englanninkieliset termit (GDPR, AI, PPE) säilytetään
- Juridinen varovaisuus: "voi tukea", "pitää harkita", "kannattaa selvittää" — ei absoluuttisia lupauksia

---

## 9. HUOLTO JA PÄIVITYKSET

### Kuukausittainen tarkistus

- Google Search Console: crawl-virheet, indeksointiongelmat
- Core Web Vitals: latausnopeus (Astro SSG pitää sen hyvänä automaattisesti)
- Rikkinäiset linkit: tarkista jos sivuja on poistettu tai slugeja muutettu

### Jos sivu poistetaan

1. Poista tiedosto `src/content/sivut/`-kansiosta
2. Lisää 301-redirect `astro.config.mjs`:aan tai `vercel.json`:iin
3. Päivitä kaikkien siihen linkittävien sivujen `sisaisetLinkit`-kentät
4. Rebuild + deploy

### Jos slug muuttuu

1. Lisää 301-redirect vanhasta slugista uuteen
2. Päivitä frontmatterin `slug`-kenttä
3. Päivitä kaikki viittaukset muiden sivujen `sisaisetLinkit`-kentissä
4. Rebuild + deploy
