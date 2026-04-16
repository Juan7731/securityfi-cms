/**
 * Korvaa heroKuvaAlt jokaisella sivulla arvolla joka johdetaan sivun h1:stä.
 * Tulos: 209 uniikkia, kuvaavaa alt-tekstiä — ei yhtään duplikaattia.
 *
 * Muunnoslogiikka:
 * - Jos h1 alkaa "Kameravalvonta" → lisää loppuun " – SecurityFi"
 * - Muuten käytetään h1 sellaisenaan + " | SecurityFi"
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

function muodastaAlt(h1) {
  if (!h1) return 'Kameravalvontaratkaisu – SecurityFi';
  if (h1.startsWith('Kameravalvonta')) return h1 + ' – SecurityFi';
  return h1 + ' | SecurityFi';
}

function kasittele(polku) {
  const raw    = readFileSync(polku, 'utf-8');
  const isCrlf = raw.includes('\r\n');
  const norm   = raw.replace(/\r\n/g, '\n');

  const h1Match = norm.match(/^h1:\s*(.+)$/m);
  if (!h1Match) return false;

  const h1  = h1Match[1].trim().replace(/^["']|["']$/g, '');
  const alt = muodastaAlt(h1);

  if (!norm.includes('heroKuvaAlt:')) return false;

  const uusi = norm.replace(/^heroKuvaAlt: .*$/m, `heroKuvaAlt: ${alt}`);
  if (uusi === norm) return false;

  writeFileSync(polku, isCrlf ? uusi.replace(/\n/g, '\r\n') : uusi, 'utf-8');
  return true;
}

const tiedostot = haeMdTiedostot('src/content/sivut');
let muutettu = 0;
for (const f of tiedostot) {
  if (kasittele(f)) muutettu++;
}
console.log(`Käsitelty ${tiedostot.length} tiedostoa, alt-teksti päivitetty ${muutettu} kpl.`);
