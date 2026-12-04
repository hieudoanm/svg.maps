# svg.maps

A collection of country and world maps as clean, resolution-independent SVGs —
plus a static gallery site to browse, preview, and download them.

Migrated from `drive/images/svg/maps` (120 MapSVG-style SVGs).

## Structure

```text
svg.maps/
├── packages/
│   ├── landing/          # @svg-maps/landing — Next.js 16 static export → GitHub Pages
│   └── data/             # @svg-maps/data — the map catalog contract (TS)
├── scripts/
│   └── generate-maps.py  # regenerate packages/data/src/maps.ts from the SVGs
├── assets/               # (reserved for generated media)
└── Makefile              # install / lint / test / build orchestration
```

## The catalog (`packages/data`)

`src/maps.ts` is the shared contract: one `SvgMap` entry per file with

- `code` — file stem / URL slug (`/maps/<code>/`, e.g. `usa`, `jpn`, `world`)
- `name` — display name
- `region` — `Africa | Americas | Asia | Europe | Oceania | World`
- `file` — SVG filename, `geoViewBox`, `width`, `height`

Helpers: `getMap(code)`, `mapsInRegion(region)`, `searchMaps(query, region?)`.

The SVG files themselves live in `packages/landing/public/maps/` so they are
served as static assets and downloadable directly.

## Landing (`packages/landing`)

Next.js static export (`output: "export"`, `basePath: "/svg.maps"` in
production) → GitHub Pages:

- `/` — hero, searchable/filterable map gallery (`MapGallery`), features, CTA
- `/maps/[code]/` — one prerendered page per map: preview, metadata, prev/next
  navigation, direct `.svg` download
- `/sitemap.xml` — home + all map pages

Asset URLs go through `src/lib/paths.ts` (`mapUrl(code)` etc.) because files in
`public/` bypass `basePath` — always build URLs with the helpers.

## Commands

```bash
pnpm install        # JS workspace (landing + data)
pnpm typecheck      # turbo: tsc --noEmit per package
pnpm lint           # turbo: eslint per package
pnpm test           # turbo: vitest per package
pnpm build          # turbo: Next.js static export → packages/landing/out

# regenerate the catalog after adding/removing SVGs
python3 scripts/generate-maps.py
```

## Conventions

- pnpm 12 + Node 26 + Turborepo; conventional commits via commitlint, husky +
  lint-staged on commit.
- `maps.ts` is generated — edit `scripts/generate-maps.py` (name/region table),
  never the output.
- Landing `src/components/molecules/` files are byte-identical across
  `hieudoanm/*/packages/landing` repos — do not fork; pass content via props.
