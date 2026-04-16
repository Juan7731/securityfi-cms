/**
 * paivita-kuvat.mjs
 * Kopioi kuvat D:\WEB 2026 KUVIA → public/images ja päivittää
 * kaikkien sisältösivujen heroKuva-kentän aihekohtaisesti.
 *
 * Käyttö: node scripts/paivita-kuvat.mjs
 */

import { readFileSync, writeFileSync, copyFileSync, existsSync } from 'fs';
import { readdirSync, statSync } from 'fs';
import { join, resolve } from 'path';

const SRC_DIR   = 'D:/WEB 2026 KUVIA';
const DEST_DIR  = resolve('public/images');
const CONTENT   = resolve('src/content/sivut');

// ── 1. KOPIOITAVAT KUVAT ──────────────────────────────────────────────────────
// [lähdetiedosto, kohdetiedosto]
const COPY_MAP = [
  ['aprteekki2.jpg',                                                                                          'apteekki-kuva.jpg'],
  ['factory-workers-analyzing-production-results-large-industrial-hall_342744-165.jpg',                       'teollisuus-halli.jpg'],
  ['rear-view-security-guard-wearing-headset-sitting-desk-surveillance-room.jpg',                             'valvomo-turvahenkilosto.jpg'],
  ['confident-young-engineer-working-outdoors-smiling-with-safety-helmet-generated-by-artificial-intelligence_188544-93918.jpg', 'ulkotyo-turvallisuuskypara.jpg'],
  ['businessman-typing-computer-city-skyline-glowing-generated-by-ai_188544-22492.jpg',                       'yritys-tyontekija.jpg'],
  ['facial-recognition-collage-concept_23-2150038887.jpg',                                                    'kasvojentunnistus.jpg'],
  ['hacker-dark-room-with-computer-monitors-world-map-screen_1142-42821.jpg',                                 'tietoturva-nayttoja.jpg'],
  ['kuka_arc_welding_automation.avif',                                                                        'teollisuus-hitsaus.avif'],
  ['neon-fingerprint-wallpaper_23-2148385076.avif',                                                           'gdpr-sormenjalkikuva.avif'],
  ['Lämpökamera.png',                                                                                         'lampokamera-laite.png'],
  ['Kulunvalvonta 1.png',                                                                                     'kulunvalvonta-laite.png'],
  ['Hälytinlaitteet.jpg',                                                                                     'halytinlaitteet.jpg'],
  ['REKKARIAsset 1@0.5x-100.jpg',                                                                             'lpr-rekisterikilpi.jpg'],
  ['Auto ja ihmistunnistus.png',                                                                              'ai-ihmistunnistus.png'],
  ['Devices Phone PC Cam.png',                                                                                'etakaytto-laitteet.png'],
  ['beautiful-view-new-york-city_23-2151002723.jpg',                                                          'kaupunkinakyma.jpg'],
  ['Makerakollaasi.jpg',                                                                                      'kamera-kollaasi.jpg'],
  ['coworkers-walking-street_23-2147729376.jpg',                                                              'kollegat-kadulla.jpg'],
  ['Ansalanka 1.jpg',                                                                                         'ansalanka.jpg'],
  ['Lifestyle - Ajax KeyPad Outdoor Jeweller-store-white.png',                                                'myymala-keypadi.png'],
  ['modern-steel-skyscraper-glossy-reflective-glass-generative-ai.jpg',                                       'moderni-rakennus.jpg'],
  ['Dahua Next Screen 1.png',                                                                                 'kamerajarjestelma-naytto.png'],
  ['Ajax viuhka 1.png',                                                                                       'ajax-tuotteet.png'],
  ['Hälytinlaitteet näppäimistö.avif',                                                                       'ajax-keypadi.avif'],
  ['HälytysalueAsset 2-100.jpg',                                                                             'halytysalue.jpg'],
  ['ihmistunnistusAsset 3-100.jpg',                                                                           'ihmistunnistus.jpg'],
  ['Lifestyle - Ajax DoorProtect Jeweller - restaurant - black.png',                                         'ravintola-ovianturi.png'],
  ['evoluutio.jpg',                                                                                          'kameravalvonta-evoluutio.jpg'],
  ['Hälytinlaitteet lämpötila.png',                                                                          'lampotila-seuranta.png'],
];

// ── 2. SLUG-PATTERN → KUVA -KARTTA ────────────────────────────────────────────
// Järjestys merkitsee: ensimmäinen osuma voittaa.
// match-kenttä verrataan sivun slug-arvoon (pieniksi kirjaimiksi).
const KUVITUKSET = [
  // Etäkäyttösivut
  { match: 'etakaytto',           kuva: '/images/etakaytto-laitteet.png',        alt: 'Etäkäyttö kameravalvontajärjestelmä – SecurityFi' },
  // Liiketoimintadata/analytiikka
  { match: 'liiketoimintadata',   kuva: '/images/ai-ihmistunnistus.png',          alt: 'Kameravalvonnan liiketoimintadata – SecurityFi' },

  // ─── Silo 1: Toimialat ──────────────────────────────────────────────────────
  { match: 'apteek',              kuva: '/images/apteekki-kuva.jpg',              alt: 'Kameravalvonta apteekissa – SecurityFi' },
  { match: 'ravintol',            kuva: '/images/ravintola-ovianturi.png',         alt: 'Kameravalvonta ravintolassa – SecurityFi' },
  { match: 'oppilait',            kuva: '/images/kollegat-kadulla.jpg',            alt: 'Kameravalvonta oppilaitoksessa – SecurityFi' },
  { match: 'koulu',               kuva: '/images/kollegat-kadulla.jpg',            alt: 'Kameravalvonta koulussa – SecurityFi' },
  { match: 'maatil',              kuva: '/images/ulkotyo-turvallisuuskypara.jpg',  alt: 'Kameravalvonta maatilalla – SecurityFi' },
  { match: 'maatalou',            kuva: '/images/ulkotyo-turvallisuuskypara.jpg',  alt: 'Kameravalvonta maataloudessa – SecurityFi' },
  { match: 'hoivakod',            kuva: '/images/valvomo-turvahenkilosto.jpg',     alt: 'Kameravalvonta hoivakodissa – SecurityFi' },
  { match: 'palveluasumi',        kuva: '/images/valvomo-turvahenkilosto.jpg',     alt: 'Kameravalvonta palveluasumisessa – SecurityFi' },
  { match: 'myymalan',            kuva: '/images/myymala-keypadi.png',             alt: 'Kameravalvonta myymälässä – SecurityFi' },
  { match: 'myymala',             kuva: '/images/myymala-keypadi.png',             alt: 'Kameravalvonta myymälässä – SecurityFi' },
  { match: 'pienyritys',          kuva: '/images/myymala-keypadi.png',             alt: 'Kameravalvonta pienyritykselle – SecurityFi' },
  { match: 'yritykselle',         kuva: '/images/yritys-tyontekija.jpg',           alt: 'Kameravalvonta yritykselle – SecurityFi' },

  // ─── Silo 2: Erityiskohteet ─────────────────────────────────────────────────
  { match: 'logistiik',           kuva: '/images/teollisuus-halli.jpg',            alt: 'Kameravalvonta logistiikassa – SecurityFi' },
  { match: 'varastoih',           kuva: '/images/teollisuus-halli.jpg',            alt: 'Kameravalvonta varastossa – SecurityFi' },
  { match: 'kriittis',            kuva: '/images/tietoturva-nayttoja.jpg',         alt: 'Kameravalvonta kriittiseen infrastruktuuriin – SecurityFi' },
  { match: 'satami',              kuva: '/images/moderni-rakennus.jpg',             alt: 'Kameravalvonta satamassa – SecurityFi' },
  { match: 'aluevalvon',          kuva: '/images/ulkotyo-turvallisuuskypara.jpg',  alt: 'Aluevalvonta ulkotiloissa – SecurityFi' },
  { match: 'ulkotil',             kuva: '/images/ulkotyo-turvallisuuskypara.jpg',  alt: 'Kameravalvonta ulkotiloissa – SecurityFi' },
  { match: 'palotorjunt',         kuva: '/images/lampokamera-laite.png',           alt: 'Palotorjunta lämpökameroilla – SecurityFi' },
  { match: 'lampokamer',          kuva: '/images/lampokamera-laite.png',           alt: 'Lämpökameravalvonta – SecurityFi' },
  { match: 'kierratys',           kuva: '/images/teollisuus-halli.jpg',            alt: 'Kameravalvonta kierrätyspisteissä – SecurityFi' },
  { match: 'kiertotalou',         kuva: '/images/teollisuus-halli.jpg',            alt: 'Kameravalvonta kiertotaloudessa – SecurityFi' },
  { match: 'kylmaasem',           kuva: '/images/myymala-keypadi.png',             alt: 'Kameravalvonta kylmäasemalla – SecurityFi' },
  { match: 'itsepalvely',         kuva: '/images/myymala-keypadi.png',             alt: 'Kameravalvonta itsepalvelumyymälässä 24/7 – SecurityFi' },
  { match: 'itsepalvelu',         kuva: '/images/myymala-keypadi.png',             alt: 'Kameravalvonta itsepalvelupisteessä – SecurityFi' },
  { match: 'teollisuute',         kuva: '/images/teollisuus-hitsaus.avif',         alt: 'Kameravalvonta teollisuuteen – SecurityFi' },
  { match: 'vaativa',             kuva: '/images/teollisuus-hitsaus.avif',         alt: 'Kameravalvonta vaativissa ympäristöissä – SecurityFi' },

  // ─── Silo 3: Teknologia ─────────────────────────────────────────────────────
  { match: 'ai-kamera',           kuva: '/images/ai-ihmistunnistus.png',           alt: 'AI-kameravalvonta – SecurityFi' },
  { match: 'kasvojentunnis',      kuva: '/images/kasvojentunnistus.jpg',           alt: 'Kasvojentunnistus kameravalvonnassa – SecurityFi' },
  { match: 'lpr',                 kuva: '/images/lpr-rekisterikilpi.jpg',          alt: 'LPR-rekisterikilpitunnistus – SecurityFi' },
  { match: 'anpr',                kuva: '/images/lpr-rekisterikilpi.jpg',          alt: 'ANPR-rekisterikilpitunnistus – SecurityFi' },
  { match: 'videoanalytiikka',    kuva: '/images/ai-ihmistunnistus.png',           alt: 'Videoanalytiikka kameravalvonnassa – SecurityFi' },
  { match: 'pilvi',               kuva: '/images/kamerajarjestelma-naytto.png',    alt: 'Pilvi- ja hybridikameravalvonta – SecurityFi' },
  { match: 'vsaas',               kuva: '/images/kamerajarjestelma-naytto.png',    alt: 'VSaaS kameravalvonta palveluna – SecurityFi' },
  { match: 'ptz',                 kuva: '/images/kamera-kollaasi.jpg',             alt: 'PTZ-kamerat – SecurityFi' },
  { match: 'automaati',           kuva: '/images/halytinlaitteet.jpg',             alt: 'Automaatiot ja hälytykset – SecurityFi' },
  { match: 'etahallint',          kuva: '/images/etakaytto-laitteet.png',          alt: 'Etähallinta kameravalvonta – SecurityFi' },
  { match: 'integraatio',         kuva: '/images/kamerajarjestelma-naytto.png',    alt: 'Integraatiot ja rajapinnat – SecurityFi' },
  { match: 'verkkotekni',         kuva: '/images/tietoturva-nayttoja.jpg',         alt: 'Verkkotekniikka ja tietoturva – SecurityFi' },
  { match: 'henkiloturva',        kuva: '/images/ulkotyo-turvallisuuskypara.jpg',  alt: 'Henkilöturvakamerat – SecurityFi' },
  { match: 'teknologia',          kuva: '/images/kamerajarjestelma-naytto.png',    alt: 'Kameravalvonnan teknologia – SecurityFi' },

  // ─── Silo 4: GDPR / Laki ────────────────────────────────────────────────────
  { match: 'gdpr',                kuva: '/images/gdpr-sormenjalkikuva.avif',       alt: 'GDPR ja kameravalvonta – SecurityFi' },
  { match: 'dpia',                kuva: '/images/gdpr-sormenjalkikuva.avif',       alt: 'DPIA ja riskienarviointi – SecurityFi' },
  { match: 'laki-suomessa',       kuva: '/images/gdpr-sormenjalkikuva.avif',       alt: 'Kameravalvonnan laki Suomessa – SecurityFi' },
  { match: 'oikeutettu',          kuva: '/images/gdpr-sormenjalkikuva.avif',       alt: 'Oikeutettu etu kameravalvonnassa – SecurityFi' },
  { match: 'tyopaikalla',         kuva: '/images/gdpr-sormenjalkikuva.avif',       alt: 'Kameravalvonta työpaikalla – SecurityFi' },
  { match: 'informoint',          kuva: '/images/gdpr-sormenjalkikuva.avif',       alt: 'Informointi ja kyltit – SecurityFi' },
  { match: 'rekisteroidy',        kuva: '/images/gdpr-sormenjalkikuva.avif',       alt: 'Rekisteröidyn oikeudet – SecurityFi' },
  { match: 'sailytysajat',        kuva: '/images/gdpr-sormenjalkikuva.avif',       alt: 'Säilytysajat ja poistokäytännöt – SecurityFi' },
  { match: 'tallenteiden',        kuva: '/images/gdpr-sormenjalkikuva.avif',       alt: 'Tallenteiden luovutus – SecurityFi' },

  // ─── Silo 5: Paikkakunnat ────────────────────────────────────────────────────
  { match: 'helsinki',            kuva: '/images/kaupunkinakyma.jpg',              alt: 'Kameravalvonta Helsinki – SecurityFi' },
  { match: 'tampere',             kuva: '/images/kaupunkinakyma.jpg',              alt: 'Kameravalvonta Tampere – SecurityFi' },
  { match: 'turku',               kuva: '/images/kaupunkinakyma.jpg',              alt: 'Kameravalvonta Turku – SecurityFi' },
  { match: 'varsinais',           kuva: '/images/kaupunkinakyma.jpg',              alt: 'Kameravalvonta Varsinais-Suomi – SecurityFi' },
  { match: 'paikkakunnat',        kuva: '/images/kaupunkinakyma.jpg',              alt: 'Kameravalvonta paikkakunnittain – SecurityFi' },

  // ─── Silo 6: Hinta ja palvelut ───────────────────────────────────────────────
  { match: 'hinta',               kuva: '/images/kamerajarjestelma-naytto.png',    alt: 'Kameravalvonnan hinta – SecurityFi' },
  { match: 'leasing',             kuva: '/images/kamerajarjestelma-naytto.png',    alt: 'Leasing ja palvelumallit – SecurityFi' },
  { match: 'huolto',              kuva: '/images/kamerajarjestelma-naytto.png',    alt: 'Huolto ja ylläpito – SecurityFi' },
  { match: 'kartoitus',           kuva: '/images/kamerajarjestelma-naytto.png',    alt: 'Kartoitus ja kuntotarkastus – SecurityFi' },
  { match: 'lisapalvelut',        kuva: '/images/kamerajarjestelma-naytto.png',    alt: 'Lisäpalvelut omiin kameroihin – SecurityFi' },
  { match: 'paivittamine',        kuva: '/images/kamerajarjestelma-naytto.png',    alt: 'Kameravalvonnan päivittäminen – SecurityFi' },
  { match: 'tallennuskapasit',    kuva: '/images/kamerajarjestelma-naytto.png',    alt: 'Tallennuskapasiteetin laajennus – SecurityFi' },

  // Yleinen fallback
  { match: 'kameravalvont',       kuva: '/images/kamera-kollaasi.jpg',             alt: 'Kameravalvonta – SecurityFi' },
];

// ── Apufunktiot ───────────────────────────────────────────────────────────────

function getSlugFromFrontmatter(content) {
  const m = content.match(/^slug:\s*(.+)$/m);
  return m ? m[1].trim().toLowerCase() : '';
}

function findKuva(slug) {
  for (const k of KUVITUKSET) {
    if (slug.includes(k.match)) return k;
  }
  return null;
}

function updateFrontmatter(content, newKuva, newAlt) {
  // Jaa frontmatter ja body
  const fmEnd = content.indexOf('\n---', 4); // toisen --- alkamisindeksi
  if (fmEnd === -1) return content;

  let fm   = content.slice(0, fmEnd);
  const body = content.slice(fmEnd); // sisältää '\n---\n...'

  // Päivitä tai lisää heroKuva
  if (fm.includes('\nheroKuva:')) {
    fm = fm.replace(/\nheroKuva:.*/, `\nheroKuva: ${newKuva}`);
  } else {
    fm = fm.trimEnd() + `\nheroKuva: ${newKuva}`;
  }

  // Päivitä tai lisää heroKuvaAlt
  if (fm.includes('\nheroKuvaAlt:')) {
    fm = fm.replace(/\nheroKuvaAlt:.*/, `\nheroKuvaAlt: ${newAlt}`);
  } else {
    fm = fm.replace(/\nheroKuva:.*/, m => `${m}\nheroKuvaAlt: ${newAlt}`);
  }

  return fm + body;
}

function getAllMdFiles(dir) {
  const files = [];
  for (const entry of readdirSync(dir)) {
    const full = join(dir, entry);
    if (statSync(full).isDirectory()) {
      files.push(...getAllMdFiles(full));
    } else if (entry.endsWith('.md')) {
      files.push(full);
    }
  }
  return files;
}

// ── 1. Kopioi kuvat ───────────────────────────────────────────────────────────
console.log('\n📁 Kopioidaan kuvia...\n');
let kopioitu = 0;
let ohitettu = 0;

for (const [src, dest] of COPY_MAP) {
  const srcPath  = join(SRC_DIR, src);
  const destPath = join(DEST_DIR, dest);

  if (!existsSync(srcPath)) {
    console.warn(`  ⚠  Ei löydy: ${src}`);
    ohitettu++;
    continue;
  }

  try {
    copyFileSync(srcPath, destPath);
    console.log(`  ✓  ${dest}`);
    kopioitu++;
  } catch (e) {
    console.error(`  ✗  ${dest}: ${e.message}`);
    ohitettu++;
  }
}

console.log(`\n  Kopioitu: ${kopioitu}, ohitettu: ${ohitettu}\n`);

// ── 2. Päivitä .md-tiedostojen heroKuva ──────────────────────────────────────
console.log('📝 Päivitetään sisältösivujen hero-kuvat...\n');

const mdFiles = getAllMdFiles(CONTENT);
let paivitetty = 0;
let muuttumaton = 0;

for (const filepath of mdFiles) {
  const content = readFileSync(filepath, 'utf-8');
  const slug    = getSlugFromFrontmatter(content);
  const kuva    = findKuva(slug);

  if (!kuva) {
    console.warn(`  ?  Ei kuvaa slugille: ${slug}`);
    muuttumaton++;
    continue;
  }

  const updated = updateFrontmatter(content, kuva.kuva, kuva.alt);
  if (updated !== content) {
    writeFileSync(filepath, updated, 'utf-8');
    console.log(`  ✓  ${slug}  →  ${kuva.kuva}`);
    paivitetty++;
  } else {
    muuttumaton++;
  }
}

console.log(`\n  Päivitetty: ${paivitetty}, muuttumaton: ${muuttumaton}`);
console.log('\n✅ Valmis!\n');
