# 05 — Data Model

## `SvgMap` (packages/data/src/maps.ts — generated)

```ts
export type MapRegion =
  | "Africa" | "Americas" | "Asia" | "Europe" | "Oceania" | "World";

export interface SvgMap {
  code: string;        // file stem + URL slug: /maps/<code>/  (e.g. "fra")
  name: string;        // display name (e.g. "France") — from NAMES table
  region: MapRegion;   // top-level folder → region
  group: string | null;// subregion folder display name, null for world/continent maps
  file: string;        // path inside public/maps/, e.g. "europe/western-europe/fra.svg"
  geoViewBox: string | null; // 'minLon minLat maxLon maxLat' from mapsvg: metadata
  width: number | null;
  height: number | null;
}
```

## File-system contract

```text
public/maps/<region-folder>/<group-folder>/<code>.svg   # grouped maps
public/maps/world/<code>.svg                            # world/continent maps
```

- `<region-folder>` ∈ `africa americas asia europe oceania world` → `MapRegion`.
- `<group-folder>` slug → display name via `GROUPS` (e.g. `western-europe` →
  `Western Europe`); `world/` has no group level.
- `<code>` is the ISO-3166-ish alpha-3 stem; slugified group names must match
  the `slug()` rules in the data tests (lowercase, `&` stripped, non-alnum → `-`).

## SVG sources

- **MapSVG exports** — carry `mapsvg:geoViewBox="…"` in the `<svg>` attributes.
- **amCharts** — no geoViewBox (`null`); CC BY 4.0, attribution required.

## Helpers

- `getMap(code)` — O(1) lookup via a `Map` built once at module load.
- `mapsInRegion(region)` — filter preserving catalog order.
- `searchMaps(query, region?)` — case-insensitive substring on name, code,
  region; empty query returns all (optionally region-scoped).
