# 11 — Deployment

## GitHub Pages

The landing package is a Next.js **static export** (`output: "export"` →
`packages/landing/out/`). Production builds set:

```ts
basePath = '/svg.maps'
assetPrefix = '/svg.maps'
```

so the site lives at <https://hieudoanm.github.io/svg.maps/>.

> `public/` assets bypass `basePath` — always reference them through
> `src/lib/paths.ts` (`BASE`, `mapUrl`).

## CI pipeline (`.github/workflows/ci.yaml`)

1. **`landing-build`** (every push/PR): pnpm install → typecheck → lint →
   test → `next build`. On `master`, uploads `packages/landing/out` as the
   Pages artifact.
2. **`landing-deploy`** (`master` only): `actions/deploy-pages` publishes the
   artifact to GitHub Pages.
3. **`data`**: typecheck/lint/test for `@svg-maps/data`.

## Local production preview

```bash
pnpm build
cd packages/landing && pnpm exec serve out   # or any static server
```

Note: locally `NODE_ENV=development` leaves `basePath` empty, so `pnpm dev`
serves at `/`; the `/svg.maps` prefix only applies to production builds.
