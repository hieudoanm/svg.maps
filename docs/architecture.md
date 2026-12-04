# Architecture (condensed)

- **`@svg-maps/data`** — generated `maps.ts` catalog (214 `SvgMap` entries:
  code/name/region/group/file/geoViewBox) + `getMap`/`mapsInRegion`/
  `searchMaps`. Source of truth for both tests and site.
- **`scripts/generate-maps.py`** — scans `packages/landing/public/maps/`,
  maps folders → region/group via `FOLDERS`/`GROUPS`, names via `NAMES`,
  parses `mapsvg:geoViewBox`, emits `maps.ts`.
- **`@svg-maps/landing`** — Next.js 16 static export; `transpilePackages`
  consumes the data package's TS source directly. `/` gallery +
  `/maps/[code]/` per-map pages via `generateStaticParams`.
- **Assets** — SVGs in `public/maps/` bypass `basePath`; all URLs go through
  `src/lib/paths.ts` (`BASE`, `mapUrl`).
- **Deploy** — `out/` → `actions/upload-pages-artifact` → GitHub Pages at
  `/svg.maps` on every master push.
