# Operations (condensed)

- **Add a map:** drop SVG in `public/maps/<region>/<group>/`, update
  `FOLDERS`/`GROUPS`/`NAMES` in `scripts/generate-maps.py` if needed, run
  `python3 scripts/generate-maps.py`, verify `pnpm test` (contract tests),
  push — CI deploys.
- **Rename/re-region:** same flow; `file` paths are derived from folders.
- **Local checks:** `make install lint test build`; `make clean` resets.
- **Licensing:** MIT for code; amCharts SVGs are CC BY 4.0 (keep attribution);
  check MapSVG export terms before commercial reuse.
- **Rollback:** revert the commit on `master` — Pages redeploys the previous
  `out/` on the next push.
