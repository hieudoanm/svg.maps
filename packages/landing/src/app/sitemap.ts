import type { MetadataRoute } from 'next';
import { MAPS } from '@svg-maps/data';

export const dynamic = 'force-static';

const SITE_URL = 'https://hieudoanm.github.io/svg.maps/';

const sitemap = (): MetadataRoute.Sitemap => [
  { url: `${SITE_URL}`, changeFrequency: 'weekly', priority: 1 },
  ...MAPS.map((m) => ({
    url: `${SITE_URL}maps/${m.code}/`,
    changeFrequency: 'monthly' as const,
    priority: 0.6,
  })),
];

export default sitemap;
