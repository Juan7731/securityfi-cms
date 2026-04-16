/**
 * Lisää hero-kuva frontmatteriin (renderöidään H1:n yläpuolelle layoutissa)
 * ja 1 kuva jokaisen H2-osion perään sisältörunkoon.
 * Tavoite: 1 hero + n×H2 = 3–6 kuvaa per sivu.
 *
 * Skripti on aina ajettavissa uudelleen — poistaa vanhat inline-kuvat ensin.
 */

import { readFileSync, writeFileSync, readdirSync, statSync } from 'fs';
import { join, extname } from 'path';

// -------------------------------------------------------------------------
// Kuvapooli per aihe: [hero, h2-1, h2-2, h2-3, h2-4]
// -------------------------------------------------------------------------
const KUVAPOOLI = {
  apteekki: [
    { kuva: 'apteekki-terveys.jpg',       alt: 'Apteekin kameravalvontaratkaisu' },
    { kuva: 'kameravalvonta-sisatila.jpg', alt: 'Kameravalvonnan sisätilaratkaisu' },
    { kuva: 'toimisto-tyopaikka.jpg',      alt: 'Turvallinen asiointitila' },
    { kuva: 'hoiva-terveyskeskus.jpg',     alt: 'Terveydenhuollon turvallisuus' },
  ],
  myymala: [
    { kuva: 'myymala-kauppa.jpg',          alt: 'Myymälän kameravalvontaratkaisu' },
    { kuva: 'kameravalvonta-sisatila.jpg', alt: 'Kameravalvonnan sisätilaratkaisu' },
    { kuva: 'kameravalvonta-yritys.jpg',   alt: 'Kaupan turvallisuusratkaisu' },
    { kuva: 'toimisto-tyopaikka.jpg',      alt: 'Asiakastilan valvonta' },
  ],
  ravintola: [
    { kuva: 'ravintola-kahvila.jpg',       alt: 'Ravintolan kameravalvontaratkaisu' },
    { kuva: 'kameravalvonta-sisatila.jpg', alt: 'Sisätilan valvontaratkaisu' },
    { kuva: 'myymala-kauppa.jpg',          alt: 'Palvelutilan turvallisuus' },
    { kuva: 'kameravalvonta-yritys.jpg',   alt: 'Ravintolaympäristön valvonta' },
  ],
  koulu: [
    { kuva: 'koulu-oppilaitos.jpg',        alt: 'Oppilaitoksen kameravalvontaratkaisu' },
    { kuva: 'toimisto-tyopaikka.jpg',      alt: 'Turvallinen oppimisympäristö' },
    { kuva: 'kameravalvonta-ulkotila.jpg', alt: 'Piha-alueen valvonta' },
    { kuva: 'kameravalvonta-sisatila.jpg', alt: 'Käytävien ja tilojen valvonta' },
  ],
  hoiva: [
    { kuva: 'hoiva-terveyskeskus.jpg',     alt: 'Hoivakodin kameravalvontaratkaisu' },
    { kuva: 'kameravalvonta-sisatila.jpg', alt: 'Sisätilojen valvontaratkaisu' },
    { kuva: 'apteekki-terveys.jpg',        alt: 'Terveydenhuollon turvallisuus' },
    { kuva: 'toimisto-tyopaikka.jpg',      alt: 'Henkilöstötilojen valvonta' },
  ],
  teollisuus: [
    { kuva: 'teollisuus-varasto.jpg',      alt: 'Teollisuuskohteen kameravalvonta' },
    { kuva: 'kameravalvonta-ulkotila.jpg', alt: 'Ulkoalueen valvontaratkaisu' },
    { kuva: 'logistiikka-satama.jpg',      alt: 'Teollisuusalueen turvallisuus' },
    { kuva: 'teknologia-data.jpg',         alt: 'Valvontajärjestelmän teknologia' },
  ],
  logistiikka: [
    { kuva: 'logistiikka-satama.jpg',      alt: 'Logistiikkakohteen kameravalvonta' },
    { kuva: 'kameravalvonta-ulkotila.jpg', alt: 'Piha- ja porttialueen valvonta' },
    { kuva: 'teollisuus-varasto.jpg',      alt: 'Varaston ja lastausalueen valvonta' },
    { kuva: 'teknologia-data.jpg',         alt: 'Valvontajärjestelmän hallinta' },
  ],
  teknologia: [
    { kuva: 'teknologia-data.jpg',         alt: 'Kameravalvonnan teknologia ja analytiikka' },
    { kuva: 'kameravalvonta-yritys.jpg',   alt: 'Moderni valvontajärjestelmä' },
    { kuva: 'kameravalvonta-sisatila.jpg', alt: 'AI-analytiikka käytännössä' },
    { kuva: 'toimisto-tyopaikka.jpg',      alt: 'Valvontakeskuksen hallinta' },
  ],
  ulkotila: [
    { kuva: 'kameravalvonta-ulkotila.jpg', alt: 'Ulkoalueen kameravalvontaratkaisu' },
    { kuva: 'teollisuus-varasto.jpg',      alt: 'Piha-alueen turvallisuus' },
    { kuva: 'logistiikka-satama.jpg',      alt: 'Aluevalvonnan ratkaisu' },
    { kuva: 'kameravalvonta-yritys.jpg',   alt: 'Ulkoalueen valvontajärjestelmä' },
  ],
  toimisto: [
    { kuva: 'toimisto-tyopaikka.jpg',      alt: 'Toimiston ja yrityksen kameravalvonta' },
    { kuva: 'kameravalvonta-sisatila.jpg', alt: 'Sisätilojen valvontaratkaisu' },
    { kuva: 'kameravalvonta-yritys.jpg',   alt: 'Yrityksen turvallisuusratkaisu' },
    { kuva: 'teknologia-data.jpg',         alt: 'Valvontajärjestelmän hallinta' },
  ],
  oletus: [
    { kuva: 'kameravalvonta-yritys.jpg',   alt: 'Kameravalvontaratkaisu yritykselle' },
    { kuva: 'kameravalvonta-sisatila.jpg', alt: 'Kameravalvonnan sisätilaratkaisu' },
    { kuva: 'toimisto-tyopaikka.jpg',      alt: 'Yrityksen turvallisuusratkaisu' },
    { kuva: 'teknologia-data.jpg',         alt: 'Valvontajärjestelmän teknologia' },
  ],
};

// Minisilot → kuvapooli
// Tarkistukset lyhyillä juurilla jotka toimivat taivutusmuotojen kanssa
function valitsePooli(miniSilo, slug) {
  const s = `${miniSilo ?? ''} ${slug ?? ''}`.toLowerCase().replace(/-/g, '').replace(/\//g, '');

  if (s.includes('apteekk'))                                              return KUVAPOOLI.apteekki;
  if (s.includes('myymal') || s.includes('itsepalvelumyym') || s.includes('kylmaasem') || s.includes('kierratysp')) return KUVAPOOLI.myymala;
  if (s.includes('ravintol') || s.includes('kahvil'))                     return KUVAPOOLI.ravintola;
  if (s.includes('koulu') || s.includes('oppilaitos') || s.includes('paivakoti')) return KUVAPOOLI.koulu;
  if (s.includes('hoivak') || s.includes('palveluasumi') || s.includes('maatilo') || s.includes('maatalout')) return KUVAPOOLI.hoiva;
  if (s.includes('teollisuut') || s.includes('vaativat') || s.includes('kriittin') || s.includes('kriittis') || s.includes('henkiloturva')) return KUVAPOOLI.teollisuus;
  if (s.includes('logistiikk') || s.includes('satami') || s.includes('varast') || s.includes('kiertotal')) return KUVAPOOLI.logistiikka;
  if (s.includes('teknologi') || s.includes('analytiikk') || s.includes('vsaas') || s.includes('pilvi') ||
      s.includes('videoanalyt') || s.includes('lpr') || s.includes('lampokamer') || s.includes('ptz') ||
      s.includes('kasvojent') || s.includes('automaatio') || s.includes('integraati') || s.includes('tallennus') ||
      s.includes('verkkotekn') || s.includes('etahallint') || s.includes('sailytys') || s.includes('paivittam')) return KUVAPOOLI.teknologia;
  if (s.includes('ulkotil') || s.includes('aluevalvont') || s.includes('kiertal'))  return KUVAPOOLI.ulkotila;
  if (s.includes('yrityksell') || s.includes('pienyrityks') || s.includes('tyopaikal') || s.includes('toimisto') ||
      s.includes('hinta') || s.includes('leasing') || s.includes('huolto') || s.includes('kartoitus') ||
      s.includes('lisapalvel') || s.includes('kayttooikeud') || s.includes('paikkakunnat') ||
      s.includes('helsinki') || s.includes('tampere') || s.includes('turku') || s.includes('varsinais') ||
      s.includes('gdpr') || s.includes('dpia') || s.includes('laki') || s.includes('oikeutettu') ||
      s.includes('rekisteroidyn') || s.includes('informointi') || s.includes('tallenteiden'))  return KUVAPOOLI.toimisto;

  return KUVAPOOLI.oletus;
}

function parseFrontmatter(normalized) {
  const match = normalized.match(/^---\n([\s\S]*?)\n---/);
  if (!match) return {};
  const fm = {};
  for (const line of match[1].split('\n')) {
    const colonIdx = line.indexOf(':');
    if (colonIdx > 0) {
      fm[line.slice(0, colonIdx).trim()] = line.slice(colonIdx + 1).trim().replace(/^["']|["']$/g, '');
    }
  }
  return fm;
}

function poistaInlineKuvat(body) {
  return body.replace(/\n\n!\[.*?\]\(\/images\/.*?\)\n/g, '\n').replace(/!\[.*?\]\(\/images\/.*?\)\n/g, '');
}

function lisaaKuvienJalkeen(body, pooli, heroIndeksi) {
  // Jaa H2-lohkoihin
  const osat = body.split(/(?=\n## )/);
  const MAX_H2_KUVAT = 4; // max 4 H2-kuvaa
  let h2Laskuri = 0;

  const uudetOsat = osat.map((osa, i) => {
    if (i === 0) return osa; // intro ennen H2:ta — ei kuvaa
    if (h2Laskuri >= MAX_H2_KUVAT) return osa;
    // Kierrä poolia heroIndeksin jälkeen
    const kuvaIdx = (heroIndeksi + 1 + h2Laskuri) % pooli.length;
    const kuva = pooli[kuvaIdx];
    h2Laskuri++;
    return osa.trimEnd() + `\n\n![${kuva.alt}](/images/${kuva.kuva})\n`;
  });

  return uudetOsat.join('');
}

function paivitaHeroFrontmatter(fmRaw, kuva) {
  const heroRivi = `heroKuva: /images/${kuva.kuva}`;
  const heroAltRivi = `heroKuvaAlt: ${kuva.alt}`;
  const lisays = `${heroRivi}\n${heroAltRivi}\n`;

  // Jos heroKuva on jo olemassa, päivitä arvo
  if (fmRaw.includes('heroKuva:')) {
    return fmRaw
      .replace(/heroKuva: .*\n/, `heroKuva: /images/${kuva.kuva}\n`)
      .replace(/heroKuvaAlt: .*\n/, `heroKuvaAlt: ${kuva.alt}\n`);
  }
  // Lisää ennen sisaisetLinkit
  if (fmRaw.includes('sisaisetLinkit:')) {
    return fmRaw.replace('sisaisetLinkit:', lisays + 'sisaisetLinkit:');
  }
  return fmRaw.replace(/\n---\n?$/, '\n' + lisays + '---\n');
}

function kasitteleTiedosto(polku) {
  const raw = readFileSync(polku, 'utf-8');
  const isCrlf = raw.includes('\r\n');
  const normalized = raw.replace(/\r\n/g, '\n');

  const fmMatch = normalized.match(/^(---\n[\s\S]*?\n---\n?)([\s\S]*)$/);
  if (!fmMatch) return false;

  let [, fm, body] = fmMatch;
  const props = parseFrontmatter(normalized);
  const pooli = valitsePooli(props.miniSilo, props.slug);
  const heroIndeksi = 0; // poolin 1. kuva on aina hero

  // 1. Poista vanhat inline-kuvat
  body = poistaInlineKuvat(body);

  // 2. Lisää/päivitä heroKuva frontmatterissa
  fm = paivitaHeroFrontmatter(fm, pooli[heroIndeksi]);

  // 3. Lisää kuva jokaisen H2:n perään (poolin loput kuvat kierrossa)
  body = lisaaKuvienJalkeen(body, pooli, heroIndeksi);

  const tulos = (fm + body).replace(/\n/g, isCrlf ? '\r\n' : '\n');
  writeFileSync(polku, tulos, 'utf-8');
  return true;
}

function haeMdTiedostot(dir) {
  const tiedostot = [];
  for (const nimi of readdirSync(dir)) {
    const koko = join(dir, nimi);
    if (statSync(koko).isDirectory()) {
      tiedostot.push(...haeMdTiedostot(koko));
    } else if (extname(nimi) === '.md') {
      tiedostot.push(koko);
    }
  }
  return tiedostot;
}

const sisaltoDir = 'D:/000_securityfi-site/src/content/sivut';
const tiedostot = haeMdTiedostot(sisaltoDir);
let muutettu = 0;
for (const f of tiedostot) {
  if (kasitteleTiedosto(f)) muutettu++;
}
console.log(`Käsitelty ${tiedostot.length} tiedostoa, päivitetty ${muutettu} kpl.`);
