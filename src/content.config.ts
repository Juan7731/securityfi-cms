import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const sivut = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/sivut' }),
  schema: z.object({
    title: z.string(),
    metaTitle: z.string(),
    metaDescription: z.string(),
    h1: z.string(),
    slug: z.string(),
    silo: z.union([z.string(), z.number()]).transform((v) => Number(v)),
    miniSilo: z.string().optional(),
    aiVastaus: z.string(),
    aiVastausOtsikko: z.string().optional(),
    ctaOtsikko: z.string(),
    ctaTeksti: z.string(),
    ctaPainike: z.string(),
    ctaHref: z.string().optional(),
    faqOtsikko: z.string().optional(),
    ogKuva: z.object({
      src: z.string(),
      alt: z.string(),
      title: z.string().optional(),
    }).optional(),
    heroKuva: z.string().optional(),
    heroKuvaAlt: z.string().optional(),
    julkaisupvm: z.string().optional(),
    paivitettyPvm: z.string().optional(),
    sisaisetLinkit: z.array(z.string()).default([]),
    jarjestys: z.number().default(0),
    faq: z.array(z.object({
      kysymys: z.string(),
      vastaus: z.string(),
    })).default([]),
  }),
});

export const collections = { sivut };
