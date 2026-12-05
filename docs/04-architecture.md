# 04 — Architecture

## Repository layout

```text
svg.maps/
├── packages/
│   ├── landing/    # @svg-maps/landing — Next.js 16 static export
│   │   ├── public/maps/<region>/<group>/<code>.svg   # the SVG assets
│   │   └── public/variants/<id>/<region>/<code>.svg    # variant renderings
│   │   └── src/
│   │       ├── app/               # /, /maps/[code]/, sitemap, error pages
│   │       ├── components/        # molecules/ (shared, byte-identical) + routes/maps/MapGallery
│   │       └── lib/paths.ts       # BASE + mapUrl() — required for public/ assets
│   └── data/       # @svg-maps/data — SvgMap types + catalog + search helpers
├── scripts/generate-maps.py       # SVG scan → packages/data/src/maps.ts
├── assets/                        # reserved for generated media
├── Makefile                       # install/lint/test/build/clean
└── .github/workflows/ci.yaml      # landing-build → Pages deploy; data job
```

## Data flow

```text
public/maps/**/*.svg ──scan──▶ scripts/generate-maps.py ──emit──▶
packages/data/src/maps.ts (MAPS, MAP_REGIONS)
        │ transpilePackages: ['@svg-maps/data']
        ▼
Next.js build: generateStaticParams() → /maps/<code>/ per entry
        ▼
out/  (static HTML + _next assets + /maps/**.svg)
        ▼
actions/upload-pages-artifact → GitHub Pages (/svg.maps)
```

## Key decisions

- **Catalog as code, not a JSON fetch.** `maps.ts` is imported at build time;
  the site has zero runtime data dependencies and fully prerenders.
- **SVGs live in `public/`** so they are downloadable verbatim and cacheable;
  the trade-off is that `public/` bypasses `basePath`, hence `src/lib/paths.ts`
  (`BASE`, `mapUrl`) is mandatory for every asset URL.
- **Generated catalog.** Folder path → `region`/`group`, file stem → `code`,
  `mapsvg:geoViewBox` → `geoViewBox`; `NAMES`/`GROUPS`/`FOLDERS` tables in the
  script own display names. Tests enforce the path contract.
- **Shared molecules.** `components/molecules/*` are byte-identical across
  `hieudoanm/*/packages/landing` repos — content is passed via props only.

---

- **`@svg-maps/data`** — generated `maps.ts` catalog (226 `SvgMap` entries:
  code/name/region/group/file/geoViewBox/variants) + `getMap`/`mapsInRegion`/
  `searchMaps`. Source of truth for both tests and site.
- **`scripts/generate-maps.py`** — scans `packages/landing/public/maps/`
  and `public/variants/<id>/<region>/`, maps folders → region/group via
  `FOLDERS`/`GROUPS`, names via `NAMES`, parses `mapsvg:geoViewBox`,
  attaches variants to same-code entries (variant-only codes get
  `file: null` + a `VARIANT_ONLY_GROUPS` subregion), emits `maps.ts`.
- **`@svg-maps/landing`** — Next.js 16 static export; `transpilePackages`
  consumes the data package's TS source directly. `/` gallery +
  `/maps/[code]/` per-map pages via `generateStaticParams`.
- **Assets** — SVGs in `public/maps/` and `public/variants/` bypass
  `basePath`; all URLs go through `src/lib/paths.ts` (`BASE`, `mapUrl`,
  `variantUrl`).
- **Deploy** — `out/` → `actions/upload-pages-artifact` → GitHub Pages at
  `/svg.maps` on every master push.
