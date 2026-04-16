# Sisäisen linkityksen säännöt — securityfi.fi

**Versio:** 1.0 | **Päivitetty:** 2026-04-07

---

## 1. PERIAATE

Sisäinen linkitys palvelee kolmea tarkoitusta:
1. **Käyttäjä** löytää saman aiheen syventävät sivut
2. **Hakurobotti** ymmärtää sivustohierarkian ja sivujen temaattiset suhteet
3. **Linkkiauktoriteetti** jakautuu siilon sisällä ylös- ja alaspäin

Jokainen linkitys on intentionaalinen. Satunnainen linkitys on pahempaa kuin ei linkitystä.

---

## 2. SILO-RAKENNE JA LINKITYSLOGIIKKA

```
Etusivu (/)
└── Siilon juurisivu (esim. kameravalvonta/)
    └── Minisiilon ankkurisivu (esim. kameravalvonta/yritykselle/)
        └── Alasivut (esim. kameravalvonta/yritykselle/etakaytto/)
            └── FAQ-sivu (kameravalvonta/yritykselle/faq/)
```

### Sallitut linkityssuunnat

| Lähde | Kohde | Sallittu |
|-------|-------|----------|
| Alasivu → ankkurisivu | `yritykselle/etakaytto` → `yritykselle` | ✅ Aina |
| Alasivu → sisarsivut (sama minisiilo) | `yritykselle/etakaytto` → `yritykselle/laki-gdpr` | ✅ Aina |
| Alasivu → FAQ-sivu (sama minisiilo) | `yritykselle/etakaytto` → `yritykselle/faq` | ✅ Aina |
| Ankkurisivu → omat alasivut | `yritykselle` → `yritykselle/etakaytto` | ✅ Aina |
| Ankkurisivu → siilon juurisivu | `yritykselle` → `kameravalvonta` | ✅ Aina |
| Siilon juurisivu → ankkurisivut | `kameravalvonta` → `yritykselle` | ✅ Aina |
| Alasivu → eri minisiilon alasivu | `yritykselle/etakaytto` → `pienyrityksille/etakaytto` | ⚠️ Vain jos aihe on sama ja lisäarvo selkeä |
| Toimialasivu → GDPR/hinta-siilo | `yritykselle` → `gdpr` | ✅ Sallittu (tukisiilo) |
| Toimialasivu → täysin eri toimialasivu | `yritykselle` → `teollisuuteen` | ❌ Ei sallittu |

---

## 3. SISAISETLINKIT-KENTÄN KÄYTTÖ

Jokaisen sivun `sisaisetLinkit`-array frontmatterissa määrittää "Lue myös" -osion sisällön.

### Suositeltu linkkimäärä per sivu

| Sivutyyppi | Linkkejä |
|-----------|---------|
| Siilon juurisivu | 4–6 (osoittaa ankkurisivuihin) |
| Minisiilon ankkurisivu | 4–6 (osoittaa omiin alasivuihin + juureen) |
| Alasivu | 3–5 (osoittaa ankkurisivuun + sisarsivuihin + FAQ:iin) |
| FAQ-sivu | 3–4 (osoittaa ankkurisivuun + tärkeimpiin alasivuihin) |

### Velvoittavat linkit per sivutyyppi

**Alasivu** — pakollinen:
- Minisiilon ankkurisivu (aina)
- FAQ-sivu (jos olemassa)
- 2–3 aiheen kannalta relevantteinta sisarsivua

**Ankkurisivu** — pakollinen:
- Siilon juurisivu (aina)
- Kaikki omat alasivut (tai tärkeimmät, max 6)
- FAQ-sivu (aina)

**FAQ-sivu** — pakollinen:
- Minisiilon ankkurisivu (aina)
- 3 tärkeintä alasivua

---

## 4. KIELLETYT LINKITYSMALLIT

### 4.1 Siiloja rikkovat poikkilinkit
Älä linkitä toimialasivu → toimialasivu eri kontekstissa ilman selvää temaattista perustetta.

```yaml
# EI NÄIN — apteekkisivu linkittää ravintolasivulle:
sisaisetLinkit:
- kameravalvonta/ravintoloihin
```

### 4.2 FAQ-sisällön hajottaminen
Älä kopioi FAQ-kysymyksiä/vastauksia muihin sivuihin. FAQ-sisältö kuuluu vain FAQ-sivuille.

### 4.3 Liian monta linkkiä
Enemmän kuin 6 linkkiä "Lue myös" -osiossa laimentaa signaalia. Valitse olennaisimmat.

---

## 5. POIKKILINKITYKSEN HYVÄKSYTTÄVÄT ERITYISTAPAUKSET

Nämä poikkilinkit ovat sallittuja ja toivottavia:

| Linkin lähde | Linkin kohde | Peruste |
|-------------|-------------|---------|
| Mikä tahansa toimialasivu | `kameravalvonta/gdpr` | Tietosuoja koskee kaikkia toimialoja |
| Mikä tahansa toimialasivu | `kameravalvonta/laki-suomessa` | Lainsäädäntö koskee kaikkia |
| Mikä tahansa toimialasivu | `kameravalvonta/hinta` | Hinnoittelu koskee kaikkia |
| Paikkakuntasivut keskenään | Helsinki ↔ Turku ↔ Tampere | Alueelliset rinnakkaissivut |
| Siilon juurisivu | Toisen siilon juurisivu | Hyväksyttävä ylänavigointitasolla |

---

## 6. TARKISTUSLISTA UUDELLE SIVULLE

- [ ] `sisaisetLinkit`-array täytetty (vähintään 3 linkkiä)
- [ ] Linkki minisiilon ankkurisivulle mukana
- [ ] Linkki minisiilon FAQ-sivulle mukana (jos olemassa)
- [ ] Ankkurisivulla on vastaavasti linkki tähän uuteen sivuun
- [ ] Kaikki slugit oikeita (ei kirjoitusvirheitä)
- [ ] Ei linkkejä eri siilon alasivuille ilman temaattista perustetta

---

## 7. TEKNINEN TOTEUTUS

```astro
<!-- SisaisetLinkit.astro renderöi "Lue myös" -osion -->
<!-- Linkit muodostetaan: /${slug} -->
<!-- Tällä hetkellä ankkuritekstinä slug — päivitys myöhemmin -->
```

Frontmatter-esimerkki:
```yaml
sisaisetLinkit:
- kameravalvonta/yritykselle             # ankkurisivu ← aina mukana
- kameravalvonta/yritykselle/laki-gdpr   # sisarsivu
- kameravalvonta/yritykselle/hinta       # sisarsivu
- kameravalvonta/yritykselle/faq         # FAQ ← aina mukana
```
