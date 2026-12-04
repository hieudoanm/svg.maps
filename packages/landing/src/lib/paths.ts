/** Base path prefix for raw asset URLs (public/ files bypass basePath). */
export const BASE =
  process.env.NODE_ENV === 'production' ? '/svg.maps' : '';

/** Public URL for a map SVG, e.g. mapUrl('can') → /svg.maps/maps/can.svg */
export const mapUrl = (code: string): string => `${BASE}/maps/${code}.svg`;
