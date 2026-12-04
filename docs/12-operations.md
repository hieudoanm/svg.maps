# 12 — Operations

## Adding or removing a map

1. Drop/move the `.svg` under
   `packages/landing/public/maps/<region>/<group>/<code>.svg`
   (`world/` files sit directly under `world/`).
2. If the folder/name is new, add entries to `FOLDERS`, `GROUPS`, `NAMES` in
   `scripts/generate-maps.py`.
3. Regenerate the catalog:

   ```bash
   python3 scripts/generate-maps.py
   ```

4. `pnpm typecheck && pnpm lint && pnpm test && pnpm build` — the data tests
   will fail if the file path contract is violated (wrong folder, bad slug,
   duplicate code).
5. Commit with a Conventional Commit message; CI deploys on merge to master.

## Changing display names / regions

Edit the tables in `scripts/generate-maps.py` — **never** `maps.ts` (it is
generated; the header says so and tests enforce the contract).

## Routine checks

```bash
make install   # pnpm install
make lint      # turbo lint
make test      # turbo test (vitest)
make build     # turbo build → packages/landing/out
make clean     # remove .next/out + python caches
```

## Licensing notes

- Repo code: MIT (`LICENSE`).
- amCharts-derived SVGs: CC BY 4.0 — keep the attribution on the home page
  and in README.md; do not strip it.
- MapSVG exports: verify per-file terms before redistributing commercially.
