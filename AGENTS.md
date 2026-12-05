# AGENTS.md — svg.maps

A collection of country/world map SVGs with a shared catalog contract
(`packages/data`) and a Next.js static-export gallery (`packages/landing`).
Migrated from `drive/images/svg/maps`.

## Structure

```text
svg.maps/
├── packages/
│   ├── landing/   # @svg-maps/landing — Next.js 16 static export → GitHub Pages (/svg.maps)
│   │   ├── public/maps/<region>/<group>/<code>.svg  # e.g. europe/western-europe/fra.svg
│   │   └── public/variants/<id>/<region>/<code>.svg  # variant renderings (hexagon/…)
│   └── data/      # @svg-maps/data — SvgMap catalog contract + search helpers
├── scripts/generate-maps.py  # regenerates packages/data/src/maps.ts
├── Makefile       # install / lint / test / build
└── .github/workflows/ci.yaml # landing-build + data jobs
```

## Commands

```bash
pnpm install && pnpm typecheck && pnpm lint && pnpm test && pnpm build
python3 scripts/generate-maps.py   # after adding/removing SVGs in public/maps or public/variants
```

## Conventions

- pnpm + Turborepo; packages are `@svg-maps/landing` and `@svg-maps/data`.
- `packages/data/src/maps.ts` is **generated** — never edit by hand; update the
  name/region table in `scripts/generate-maps.py` and re-run it.
- SVGs live in `packages/landing/public/maps/<region>/<group>/<code>.svg`
  (`world/` files sit directly under `world/`); folders map to the catalog
  `region`/`group`, the stem is `code` and the `/maps/<code>/` slug.
  Two sources: MapSVG exports and amCharts (CC BY 4.0 — keep the attribution
  on the home page).
- Variant renderings live in `packages/landing/public/variants/<id>/<region>/<code>.svg`
  (no group level) and attach to the `SvgMap` entry with the same `code` via
  `SvgMap.variants` (`id`/`label` come from the generator's `VARIANTS` table).
  A variant `code` with no standard SVG becomes a variant-only entry
  (`file: null`, subregion from `VARIANT_ONLY_GROUPS`) — e.g. the 195 hexagon
  cartograms migrated from `hieudoanm.github.io/images/svg/maps/hexagon`.
- `basePath` is `/svg.maps` in production; `public/` files bypass it — always
  use `src/lib/paths.ts` helpers (`mapUrl`, `BASE`) for asset URLs.
- Landing `src/components/molecules/` are byte-identical across
  `hieudoanm/*/packages/landing` repos — do not fork; pass content via props.
- Husky pre-commit runs lint-staged (prettier); commit-msg enforces
  Conventional Commits.

## Validation

`pnpm typecheck && pnpm lint && pnpm test && pnpm build` must pass; build emits
`packages/landing/out/` with ~216 static pages (home + one per map + sitemap).
