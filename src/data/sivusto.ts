import data from './sivusto.yaml';

export interface Kuva {
  src: string;
  alt: string;
  title?: string;
}

export const sivusto = {
  nimi: data.nimi as string,
  baseUrl: data.baseUrl as string,
  ogKuva: data.ogKuva as Kuva,
};
