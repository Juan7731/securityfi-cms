import data from './footer.yaml';

export interface FooterLinkki {
  label: string;
  href: string;
}

export interface FooterSarake {
  otsikko: string;
  linkit: FooterLinkki[];
}

export const footerSarakkeet: FooterSarake[] = data.sarakkeet;
export const footerKopiointiTeksti: string = data.kopiointiTeksti;
export const footerData = data;
