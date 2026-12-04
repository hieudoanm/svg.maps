# 09 — Testing Strategy

## Unit / contract tests

- `packages/data/tests/maps.test.ts` (Vitest) enforces the catalog contract:
  - exactly **214** entries, unique `code`s;
  - every `file` matches `<region>/<group>/<code>.svg` (or `world/<code>.svg`);
  - every `region` is in `MAP_REGIONS`;
  - `getMap`/`searchMaps`/`mapsInRegion` behaviour incl. edge cases;
  - Oceania membership snapshot.
- `packages/landing` Vitest suite for components/lib (`passWithNoTests` safe).

## What is intentionally not tested

- Pixel rendering of SVGs (they are vendor assets).
- Playwright e2e — the site is fully static; contract tests + static export
  cover the risk surface. (Add e2e if interactive gallery behaviour grows.)

## CI gates (`.github/workflows/ci.yaml`)

| Job | Steps |
| --- | ----- |
| `landing-build` | install → typecheck → lint → test → `next build` → Pages artifact (master) |
| `landing-deploy` | `actions/deploy-pages` on master |
| `data` | typecheck → lint → test for `@svg-maps/data` |

All jobs run on push to `master`, PRs to `master`, and manual dispatch.
`pnpm install --frozen-lockfile` keeps builds deterministic.
