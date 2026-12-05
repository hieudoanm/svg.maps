# 00 — Overview

**svg.maps** is a collection of country and world maps shipped as clean,
resolution-independent SVG files, plus a static gallery website to browse,
preview, search, and download them.

It was migrated out of `drive/images/svg/maps` (the original 120 MapSVG-style
exports) into a standalone repository with a shared catalog contract
(`packages/data`) and a Next.js static-export gallery (`packages/landing`).

## Goals

- Every map is a single self-contained `.svg` file, organised by
  `region/group/code` on disk.
- One generated catalog (`packages/data/src/maps.ts`) is the single source of
  truth for code, name, region, group, file path, and geo metadata.
- The gallery is a fully static site — no server, no client data fetching —
  deployed to GitHub Pages at `https://hieudoanm.github.io/svg.maps/`.

## Non-goals

- No map rendering engine, tile server, or interactive GIS features.
- No user accounts, uploads, or server-side storage.
- No API beyond what the static site itself serves.

## Scale

- **226 maps** across 6 regions (Africa, Americas, Asia, Europe, Oceania,
  World) and ~30 subregion groups.
- ~216 prerendered static pages (home + one page per map + sitemap).
- Two SVG sources: original MapSVG exports (`mapsvg:geoViewBox` metadata) and
  amCharts country/territory maps (CC BY 4.0, attribution kept on the site).
