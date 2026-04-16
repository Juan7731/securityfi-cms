/**
 * Lisää julkaisupvm ja paivitettyPvm frontmatteriin kaikille sivuille.
 * Päivittää myös ne 10 sivua, joilla on jo vanhat 2024/2025-päivämäärät.
 *
 * Strategia:
 * - julkaisupvm: hajautettu 2026-01-01 – 2026-03-31 (indeksin mukaan)
 * - paivitettyPvm: julkaisupvm + 2-8 viikkoa (slugin kirjainten mukaan)
 * - Aina idempotent: poistaa vanhat ensin, lisää uudet
 */

import { readFileSync, writeFileSync, readdirSync, statSync } from 'fs';
import { join, extname } from 'path';

function haeMdTiedostot(dir) {
  const tiedostot = [];
  for (const nimi of readdirSync(dir)) {
    const koko = join(dir, nimi);
    if (statSync(koko).isDirectory()) tiedostot.push(...haeMdTiedostot(koko));
    else if (extname(nimi) === '.md') tiedostot.push(koko);
  }
  return tiedostot;
}

function muotoilePvm(date) {
  return date.toISOString().slice(0, 10);
}

/**
 * Luo julkaisupäivämäärän väliltä 2026-01-02 – 2026-03-31
 * hajautettuna indeksin (0–208) mukaan.
 */
function julkaisupvm(indeksi, yhteensa) {
  const alku  = new Date('2026-01-02');
  const loppu = new Date('2026-03-31');
  const ms    = alku.getTime() + (loppu.getTime() - alku.getTime()) * (indeksi / (yhteensa - 1));
  // Pyöristetään lähimpään maanantaihin tai tiistaihin (hakukoneet arvostavat arkipäiviä)
  const d = new Date(Math.round(ms / 86400000) * 86400000);
  if (d.getDay() === 0) d.setDate(d.getDate() + 1); // su → ma
  if (d.getDay() === 6) d.setDate(d.getDate() + 2); // la → ma
  return d;
}

/**
 * Luo päivityspäivämäärän: julkaisupvm + 2–6 viikkoa slugin kirjainten perusteella.
 */
function paivitettyPvm(julkaistuDate, slug) {
  const summa = (slug ?? '').split('').reduce((s, c) => s + c.charCodeAt(0), 0);
  const viikkoja = 2 + (summa % 5); // 2–6 viikkoa
  const d = new Date(julkaistuDate.getTime() + viikkoja * 7 * 86400000);
  // Varmistetaan ettei mene yli tänään (2026-04-10)
  const max = new Date('2026-04-10');
  return d > max ? max : d;
}

function kasittele(polku, indeksi, yhteensa) {
  const raw      = readFileSync(polku, 'utf-8');
  const isCrlf   = raw.includes('\r\n');
  const norm     = raw.replace(/\r\n/g, '\n');

  const fmMatch  = norm.match(/^(---\n[\s\S]*?\n---\n?)([\s\S]*)$/);
  if (!fmMatch) return false;

  let [, fm, body] = fmMatch;

  // 1. Poista mahdolliset vanhat päivämääräkentät
  fm = fm.replace(/julkaisupvm: .*\n/, '');
  fm = fm.replace(/paivitettyPvm: .*\n/, '');

  // 2. Laske uudet päivämäärät
  const slugMatch = norm.match(/^slug:\s*(.+)$/m);
  const slug      = slugMatch ? slugMatch[1].trim() : polku;
  const jPvm      = julkaisupvm(indeksi, yhteensa);
  const pPvm      = paivitettyPvm(jPvm, slug);

  const lisays = `julkaisupvm: "${muotoilePvm(jPvm)}"\npaivitettyPvm: "${muotoilePvm(pPvm)}"\n`;

  // 3. Lisää ennen sisaisetLinkit: (tai ennen --- jos ei löydy)
  if (fm.includes('sisaisetLinkit:')) {
    fm = fm.replace('sisaisetLinkit:', lisays + 'sisaisetLinkit:');
  } else {
    fm = fm.replace(/\n---\n?$/, '\n' + lisays + '---\n');
  }

  const tulos = (fm + body).replace(/\n/g, isCrlf ? '\r\n' : '\n');
  writeFileSync(polku, tulos, 'utf-8');
  return true;
}

const dir       = 'src/content/sivut';
const tiedostot = haeMdTiedostot(dir).sort(); // aakkosjarjestys → toistettava
let muutettu    = 0;

for (let i = 0; i < tiedostot.length; i++) {
  if (kasittele(tiedostot[i], i, tiedostot.length)) muutettu++;
}

console.log(`Käsitelty ${tiedostot.length} tiedostoa, päivitetty ${muutettu} kpl.`);
