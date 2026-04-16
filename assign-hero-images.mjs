#!/usr/bin/env node
/**
 * assign-hero-images.mjs
 * Assigns contextually relevant heroKuva to all 209 MD pages
 * based on slug + h1 keyword matching.
 * Uses short Finnish word roots that match all inflected forms.
 */

import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const CONTENT_DIR = path.join(__dirname, 'src/content/sivut');

// -----------------------------------------------------------------------
// Keyword rules — roots match Finnish inflected forms (use 5-7 char stems)
// Priority: first match wins (most specific rules first)
// -----------------------------------------------------------------------
const RULES = [
  // --- Toimialakohtaiset ---
  {
    keys: ['apteekk', 'laakekaapit', 'resepti', 'farmasi'],
    img: '/images/apteekki-terveys.jpg',
    alt: 'Kameravalvonta apteekkeihin – SecurityFi',
  },
  {
    keys: ['hoivakot', 'palveluasumin', 'terveyskeskus', 'palveluko', 'dementia', 'vanhainko'],
    img: '/images/hoiva-terveyskeskus.jpg',
    alt: 'Kameravalvonta hoivakoteihin – SecurityFi',
  },
  {
    keys: ['koulu', 'oppilaito', 'paivakot', 'päiväkot', 'yliopisto', 'ammattikoulu', 'korkeakoulu', 'kampus'],
    img: '/images/koulu-oppilaitos.jpg',
    alt: 'Kameravalvonta oppilaitoksiin – SecurityFi',
  },
  {
    keys: ['myymäl', 'myymäl', 'myymal', 'kauppa', 'vahittais', 'vähittäis', 'ostoskeskus', 'kaupp'],
    img: '/images/myymala-kauppa.jpg',
    alt: 'Kameravalvonta myymälöihin – SecurityFi',
  },
  {
    keys: ['ravintola', 'kahvila', 'baari', 'ruokailu', 'ravitsemi'],
    img: '/images/ravintola-kahvila.jpg',
    alt: 'Kameravalvonta ravintoloihin – SecurityFi',
  },
  {
    keys: ['satama', 'lentokentt', 'terminaali', 'kontti'],
    img: '/images/logistiikka-satama.jpg',
    alt: 'Kameravalvonta satamiin ja terminaaleihin – SecurityFi',
  },
  {
    keys: ['logistiikk', 'kuljetusyritys', 'kuljetus', 'jakelukeskus', 'toimitusketju'],
    img: '/images/logistiikka-satama.jpg',
    alt: 'Kameravalvonta logistiikka-alalle – SecurityFi',
  },
  {
    keys: ['rakennustyom', 'tyomaa', 'työmaa', 'rakennushanke', 'rakennusko'],
    img: '/images/rakennustyomaa.jpg',
    alt: 'Kameravalvonta rakennustyömaille – SecurityFi',
  },
  {
    keys: ['sec-tyomaa', 'tyomaalle'],
    img: '/images/sec-tyomaa.webp',
    alt: 'Kameravalvonta työmaaympäristöön – SecurityFi',
  },
  {
    keys: ['teollisuus', 'tuotanto', 'tehdas', 'tuotantolait'],
    img: '/images/teollisuus-tyontekijat.jpg',
    alt: 'Kameravalvonta teollisuuteen – SecurityFi',
  },
  {
    keys: ['hakkivarast', 'häkkivarast', 'häkkitila', 'hakkitila'],
    img: '/images/hakkivarasto-valvonta.png',
    alt: 'Kameravalvonta häkkivarastoihin – SecurityFi',
  },
  {
    keys: ['varasto', 'halli', 'varastointi', 'logistiikkahalli'],
    img: '/images/teollisuus-varasto.jpg',
    alt: 'Kameravalvonta varastoihin – SecurityFi',
  },
  {
    keys: ['taloyhtio', 'taloyhtiö', 'asunto-osakeyhtio', 'kerrostalo', 'kiinteisto', 'kiinteistö', 'asoy'],
    img: '/images/taloyhtio-kamerat.png',
    alt: 'Kameravalvonta taloyhtiöihin – SecurityFi',
  },
  {
    keys: ['maatila', 'maatalous', 'pelto', 'elainsuo', 'eläintila', 'kotielain'],
    img: '/images/kameravalvonta-ulkotila.jpg',
    alt: 'Kameravalvonta maatiloille – SecurityFi',
  },
  {
    keys: ['ulkotila', 'ulkoalue', 'parkkipaik', 'pysakointi', 'pysäköinti', 'piha-alue', 'ulkopiha'],
    img: '/images/kameravalvonta-ulkotila.jpg',
    alt: 'Ulkotilojen kameravalvonta – SecurityFi',
  },
  {
    keys: ['toimisto', 'henkilosto', 'henkilöstö', 'tyotila', 'työtila', 'toimitila'],
    img: '/images/toimisto-tyopaikka.jpg',
    alt: 'Kameravalvonta toimistoihin – SecurityFi',
  },

  // --- GDPR ja laki ---
  {
    keys: ['gdpr', 'tietosuoja', 'rekisteriselost', 'tietosuojaseloste', 'tietosuojakay'],
    img: '/images/sec-gdpr.webp',
    alt: 'Kameravalvonta ja GDPR – SecurityFi',
  },
  {
    keys: ['taloyhtio-gdpr', 'taloyhtio-tietosuoja'],
    img: '/images/taloyhtio-gdpr.png',
    alt: 'Taloyhtiön kameravalvonta ja GDPR – SecurityFi',
  },
  {
    keys: ['taloyhtio-lakisaat', 'lakisaateiset-velvoitteet'],
    img: '/images/taloyhtio-lakisaateiset.png',
    alt: 'Taloyhtiön lakisääteiset velvoitteet – SecurityFi',
  },
  {
    keys: ['taloyhtio-ilkivalt', 'taloyhtion-vandalismi'],
    img: '/images/taloyhtio-ilkivalta.png',
    alt: 'Taloyhtiön kameravalvonta ilkivallan ehkäisyyn – SecurityFi',
  },
  {
    keys: ['lakisaatein', 'lakisääteinen', 'lainsaadanto', 'lainsäädäntö', 'oikeutettu-etu', 'sailytysaj'],
    img: '/images/taloyhtio-lakisaateiset.png',
    alt: 'Kameravalvonnan lakivaatimukset – SecurityFi',
  },

  // --- Kulunvalvonta ---
  {
    keys: ['kulunvalvont', 'kulkuoikeus', 'kulkuportti', 'avainkortti', 'rfid', 'paasynvalvont'],
    img: '/images/sec-kulunvalvonta.webp',
    alt: 'Kulunvalvonta – SecurityFi',
  },
  {
    keys: ['sormenjalki', 'biometri', 'kasvojentunnistu'],
    img: '/images/sec-sormenjalki.webp',
    alt: 'Biometrinen kulunvalvonta – SecurityFi',
  },
  {
    keys: ['kulkuportti', 'porttijarjestelm'],
    img: '/images/sec-kulkuportit.webp',
    alt: 'Kulkuportit – SecurityFi',
  },

  // --- Teknologia ---
  {
    keys: ['lampokamer', 'lämpökamer', 'terminen', 'lampotilaseur', 'lämpötilaseur'],
    img: '/images/sec-lampokamera.webp',
    alt: 'Lämpökameravalvonta – SecurityFi',
  },
  {
    keys: ['lampotilaseur', 'lampotilahaly', 'lampotila', 'lämpötila'],
    img: '/images/sec-lampotila.webp',
    alt: 'Lämpötilaseuranta – SecurityFi',
  },
  {
    keys: ['ilmanlaatu', 'co2', 'hiilidioksid', 'ilmanlaatuvalvont'],
    img: '/images/sec-ilmanlaatu.webp',
    alt: 'Ilmanlaatuseuranta – SecurityFi',
  },
  {
    keys: ['ptz', 'motorisoi', 'kaantyva', 'kääntyvä', 'moottorikamer'],
    img: '/images/sec-moottorikamerat.webp',
    alt: 'PTZ-moottorikamerat valvontaan – SecurityFi',
  },
  {
    keys: ['ihmistunnistu', 'henkilotunnistu', 'henkilötunnistu'],
    img: '/images/sec-ihmistunnistus.webp',
    alt: 'AI-ihmistunnistus kameravalvonnassa – SecurityFi',
  },
  {
    keys: ['autotunnistu', 'ajoneuvontunnistu', 'rekisterikilpi', 'lpr', 'anpr'],
    img: '/images/sec-auto-ihmistunnistus.webp',
    alt: 'Auto- ja ihmistunnistus kameravalvonnassa – SecurityFi',
  },
  {
    keys: ['tekoaly', 'tekoäly', 'ai-', 'analytiikk', 'alyvalvont', 'älyvalvont'],
    img: '/images/sec-auto-ihmistunnistus.webp',
    alt: 'AI-valvonta ja analytiikka – SecurityFi',
  },
  {
    keys: ['etakaytto', 'etäkäyttö', 'etavalvont', 'etävalvont', 'etakuva', 'etäkuva', 'kaukokay'],
    img: '/images/sec-alykasta-etakuvavalvontaa.webp',
    alt: 'Etäkuvavalvonta mobiilisovelluksella – SecurityFi',
  },
  {
    keys: ['dmss', 'lechange'],
    img: '/images/dmss-mobiilisovellus.png',
    alt: 'DMSS-mobiilisovellus – SecurityFi',
  },
  {
    keys: ['mobiilisovellus', 'mobiilikay', 'älypuhelin', 'alypuhelin', 'sovellus'],
    img: '/images/sec-mobiilisovellus-helppo.png',
    alt: 'Kameravalvonta mobiilisovelluksella – SecurityFi',
  },
  {
    keys: ['puhekuulutus', 'aanihaly', 'äänihälytys', 'kaiutin'],
    img: '/images/sec-puhekuulutukset.webp',
    alt: 'Puhekuulutukset kameravalvonnassa – SecurityFi',
  },
  {
    keys: ['liiketunnistin', 'liiketunnistu', 'liiketunnist'],
    img: '/images/sec-liiketunnistin.webp',
    alt: 'Liiketunnistimet – SecurityFi',
  },
  {
    keys: ['ikkunatunnistin', 'lasirikkotunnistin', 'ovitunnistin', 'magneettikytkin'],
    img: '/images/sec-ikkunatunnistin.webp',
    alt: 'Ikkuna- ja ovitunnistimet – SecurityFi',
  },
  {
    keys: ['nappaimisto', 'hälytyspainike', 'halypainike', 'kosketusnaytt', 'ohjauspaneeli'],
    img: '/images/sec-kayttonappaimisto.webp',
    alt: 'Hälytysjärjestelmän näppäimistö – SecurityFi',
  },
  {
    keys: ['halytinjarjestelm', 'hälytinjärjestelm', 'murtoilmaisu', 'halytysjarjestelm'],
    img: '/images/sec-halytinlaitevalikoima.webp',
    alt: 'Hälytysjärjestelmät – SecurityFi',
  },
  {
    keys: ['halytinlaitteet', 'halytinlaitevalikoim', 'halylaitteet'],
    img: '/images/sec-halytinlaitteet.webp',
    alt: 'Hälytinlaitteet – SecurityFi',
  },
  {
    keys: ['paloilmoitin', 'palotunnistin', 'paloilmaisin', 'savuilmaisin', 'palopelti'],
    img: '/images/sec-paloilmoitin.webp',
    alt: 'Paloilmaisin ja palotunnistimet – SecurityFi',
  },
  {
    keys: ['kuvanlaatu', 'resoluutio', 'tarkkuus', 'megapikseli', '4k', 'fullhd', 'uhd'],
    img: '/images/sec-tarkka-kuva.webp',
    alt: 'Tarkka kuvanlaatu kameravalvonnassa – SecurityFi',
  },
  {
    keys: ['alykkaat', 'älykkäät', 'alykamer', 'älykamer'],
    img: '/images/alykkaät-kamerat.png',
    alt: 'Älykkäät kamerat – SecurityFi',
  },
  {
    keys: ['alykamer-eta', 'alykamera-eta', 'etakamer'],
    img: '/images/alykamera-eta.png',
    alt: 'Älykäs etäkamera – SecurityFi',
  },
  {
    keys: ['lisakamer', 'lisäkamer', 'laajennus'],
    img: '/images/lisakamerat.png',
    alt: 'Lisäkamerat valvontaan – SecurityFi',
  },
  {
    keys: ['lisalaitteet-halyttimihin', 'halytinlisalaitt', 'pistorasia'],
    img: '/images/sec-pistorasia.webp',
    alt: 'Lisälaitteet hälytysjärjestelmiin – SecurityFi',
  },
  {
    keys: ['alypistoke', 'älypistoke', 'alylukko', 'älylukkko'],
    img: '/images/alypistoke.png',
    alt: 'Älypitokkeet ja lisälaitteet – SecurityFi',
  },
  {
    keys: ['tallennus', 'tallentim', 'nvr', 'dvr', 'videonauhuri', 'tallennuskapas'],
    img: '/images/sec-kamerat-2.webp',
    alt: 'Kameravalvontajärjestelmä tallentimella – SecurityFi',
  },
  {
    keys: ['pilvipalvelu', 'pilvi', 'cloud'],
    img: '/images/sec-laitteet-puhelin-pc.webp',
    alt: 'Kameravalvonta pilvipalvelulla – SecurityFi',
  },
  {
    keys: ['halytyskeskus', 'hälytyskeskus', 'valvomo', 'vartiointipalvelu', 'vastaanottopalvelu'],
    img: '/images/sec-halytyskeskuspalvelut.webp',
    alt: 'Hälytyskeskus ja valvomo – SecurityFi',
  },
  {
    keys: ['tyomaaturvallisuus', 'tyomaakuvake', 'turvallisuusjohtamin'],
    img: '/images/sec-tyomaaturvallisuus.webp',
    alt: 'Työmaavalvonta ja -turvallisuus – SecurityFi',
  },
  {
    keys: ['kilpailuta-halytinjarjestelm', 'halytinjarjest-hinta'],
    img: '/images/sec-kilpailuta-halytinjarjestelma.webp',
    alt: 'Kilpailuta hälytysjärjestelmä – SecurityFi',
  },
  {
    keys: ['graffiti', 'ilkivalta', 'vandalismi', 'tuhopoltto'],
    img: '/images/sec-graffitiseina.webp',
    alt: 'Kameravalvonta ilkivallan ehkäisyyn – SecurityFi',
  },
  {
    keys: ['huolto', 'yllapito', 'ylläpito', 'kunnossapito', 'huoltopalvelu', 'elinkaari'],
    img: '/images/sec-huoltopalvelu.webp',
    alt: 'Kameravalvonnan huoltopalvelu – SecurityFi',
  },
  {
    keys: ['hinta', 'kustannus', 'budjetti', 'tarjous', 'kilpailut', 'leasing', 'palvelumalli'],
    img: '/images/kilpailuta-turvapalvelut.png',
    alt: 'Kameravalvonnan hinta ja kustannukset – SecurityFi',
  },
  {
    keys: ['vinkkipalkkio', 'vihjepalkkio', 'ilmoita rikok', 'anonymisoitu'],
    img: '/images/vinkkipalkkio.png',
    alt: 'Vinkkipalkkio kameravalvonnassa – SecurityFi',
  },
  {
    keys: ['sahkopotkupyor', 'sähköpotkulaut', 'mikromobiliteet', 'potkulauta'],
    img: '/images/sahkopotkupyora.jpg',
    alt: 'Sähköpotkulautojen valvonta – SecurityFi',
  },
  {
    keys: ['faq', 'usein-kysytyt', 'kysymykset'],
    img: '/images/sec-kamerakollaasi.webp',
    alt: 'Usein kysytyt kysymykset kameravalvonnasta – SecurityFi',
  },
  {
    keys: ['asennuspalvelu', 'asennus', 'kayttoonotto', 'käyttöönotto', 'kartoitus'],
    img: '/images/kamerajarjestelma-pro.png',
    alt: 'Kameravalvonnan asennus ja käyttöönotto – SecurityFi',
  },
  {
    keys: ['liiketoimintadata', 'asiakasvirta', 'kavijam', 'kävijäm', 'analysi'],
    img: '/images/teknologia-data.jpg',
    alt: 'Kameravalvonta liiketoimintadatan keruussa – SecurityFi',
  },
  {
    keys: ['helsinki', 'tampere', 'espoo', 'oulu', 'turku', 'jyvaskyl', 'jyväskyl', 'kuopio', 'lahti', 'vantaa',
            'porilainen', 'rovaniemi', 'joensuu', 'lappeenrant', 'uusimaa', 'varsinais-suomi', 'pirkanmaa'],
    img: '/images/sec-kaksi-kameraa.webp',
    alt: 'Kameravalvonta paikkakunnalla – SecurityFi',
  },
  {
    keys: ['paikkakunnat'],
    img: '/images/sec-kamerakollaasi.webp',
    alt: 'Kameravalvonta paikkakunnilla – SecurityFi',
  },
  {
    keys: ['kameravalvonta-yritys', 'yritykselle', 'pk-yritys', 'yritysasiak'],
    img: '/images/kameravalvonta-yritys.jpg',
    alt: 'Kameravalvonta yrityksille – SecurityFi',
  },
];

// Silo default images (if no keyword matches)
const SILO_DEFAULTS = {
  1: { img: '/images/kameravalvonta-yritys.jpg', alt: 'Kameravalvonta yrityksille – SecurityFi' },
  2: { img: '/images/kameravalvonta-ulkotila.jpg', alt: 'Kameravalvonta vaativiin kohteisiin – SecurityFi' },
  3: { img: '/images/kamerajarjestelma-pro.png', alt: 'Kameravalvontateknologia – SecurityFi' },
  4: { img: '/images/sec-gdpr.webp', alt: 'Kameravalvonta, GDPR ja laki – SecurityFi' },
  5: { img: '/images/sec-kaksi-kameraa.webp', alt: 'Kameravalvonta paikkakunnilla – SecurityFi' },
  6: { img: '/images/kilpailuta-turvapalvelut.png', alt: 'Kameravalvonnan hinta ja palvelut – SecurityFi' },
};

// -----------------------------------------------------------------------
// Helpers
// -----------------------------------------------------------------------
function normalize(str) {
  return (str || '')
    .toLowerCase()
    .replace(/ä/g, 'a')
    .replace(/å/g, 'a')
    .replace(/ö/g, 'o')
    .replace(/[-_/]/g, ' ');
}

function findBestImage(slug, h1, silo) {
  const text = normalize(slug + ' ' + h1);

  for (const rule of RULES) {
    for (const key of rule.keys) {
      const normKey = normalize(key);
      if (text.includes(normKey)) {
        return { img: rule.img, alt: rule.alt };
      }
    }
  }

  return SILO_DEFAULTS[silo] || SILO_DEFAULTS[1];
}

function parseFrontmatter(content) {
  const norm = content.replace(/\r\n/g, '\n');
  const match = norm.match(/^---\n([\s\S]*?)\n---/);
  if (!match) return null;
  return match[1];
}

function getField(fm, field) {
  const clean = (fm || '').replace(/\r/g, '');
  // Handle simple single-line values
  const match = clean.match(new RegExp(`^${field}:\\s*(.+)$`, 'm'));
  if (!match) return '';
  return match[1].trim().replace(/^['"]|['"]$/g, '');
}

function updateHeroFields(content, img, alt) {
  const crlf = content.includes('\r\n');
  const norm = content.replace(/\r\n/g, '\n');

  const fmMatch = norm.match(/^---\n([\s\S]*?)\n---/);
  if (!fmMatch) return content;

  let fmStr = fmMatch[1];

  // Remove existing heroKuva / heroKuvaAlt lines
  fmStr = fmStr.replace(/^heroKuva:.*$/m, '').replace(/^heroKuvaAlt:.*$/m, '');
  // Clean up extra blank lines
  fmStr = fmStr.replace(/\n{3,}/g, '\n\n').replace(/^\n+/, '').trimEnd();

  // Add hero fields
  fmStr = fmStr + `\nheroKuva: ${img}\nheroKuvaAlt: ${alt}`;

  const result = norm.replace(/^---\n[\s\S]*?\n---/, `---\n${fmStr}\n---`);
  return crlf ? result.replace(/\n/g, '\r\n') : result;
}

// -----------------------------------------------------------------------
// Main
// -----------------------------------------------------------------------
let updated = 0;

function processDir(dir) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) { processDir(fullPath); continue; }
    if (!entry.name.endsWith('.md')) continue;

    const content = fs.readFileSync(fullPath, 'utf8');
    const fm = parseFrontmatter(content);
    if (!fm) continue;

    const slug = getField(fm, 'slug');
    const h1 = getField(fm, 'h1');
    const siloRaw = getField(fm, 'silo');
    const silo = parseInt(siloRaw) || 1;

    const { img, alt } = findBestImage(slug, h1, silo);
    const newContent = updateHeroFields(content, img, alt);

    fs.writeFileSync(fullPath, newContent, 'utf8');
    updated++;
    console.log(`[${silo}] ${slug} → ${img}`);
  }
}

processDir(CONTENT_DIR);
console.log(`\nValmis. Päivitetty: ${updated}`);
