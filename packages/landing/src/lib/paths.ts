/** Base path prefix for raw asset URLs (public/ files bypass basePath). */
export const BASE =
  process.env.NODE_ENV === 'production' ? '/svg.maps' : '';

/** Public URL for a map SVG file, e.g. mapUrl('africa/ago.svg'). */
export const mapUrl = (file: string): string => `${BASE}/maps/${file}`;
