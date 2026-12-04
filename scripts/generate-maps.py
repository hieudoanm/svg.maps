#!/usr/bin/env python3
"""Generate packages/data/src/maps.ts from the SVG files in
packages/landing/public/maps + the ISO alpha-3 name/region table below."""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAPS_DIR = os.path.join(ROOT, "packages/landing/public/maps")
OUT = os.path.join(ROOT, "packages/data/src/maps.ts")

# code -> (name, region)
# regions: Africa, Asia, Europe, Americas, Oceania, World
TABLE = {
    "africa": ("Africa", "World"),
    "world": ("World", "World"),
    "ago": ("Angola", "Africa"),
    "and": ("Andorra", "Europe"),
    "are": ("United Arab Emirates", "Asia"),
    "arg": ("Argentina", "Americas"),
    "arm": ("Armenia", "Asia"),
    "aus": ("Australia", "Oceania"),
    "aut": ("Austria", "Europe"),
    "aze": ("Azerbaijan", "Asia"),
    "bdi": ("Burundi", "Africa"),
    "bel": ("Belgium", "Europe"),
    "bfa": ("Burkina Faso", "Africa"),
    "bgd": ("Bangladesh", "Asia"),
    "bgr": ("Bulgaria", "Europe"),
    "bhr": ("Bahrain", "Asia"),
    "bhs": ("Bahamas", "Americas"),
    "bih": ("Bosnia and Herzegovina", "Europe"),
    "blr": ("Belarus", "Europe"),
    "bol": ("Bolivia", "Americas"),
    "bra": ("Brazil", "Americas"),
    "brn": ("Brunei", "Asia"),
    "btn": ("Bhutan", "Asia"),
    "bwa": ("Botswana", "Africa"),
    "caf": ("Central African Republic", "Africa"),
    "can": ("Canada", "Americas"),
    "che": ("Switzerland", "Europe"),
    "chn": ("China", "Asia"),
    "civ": ("Côte d'Ivoire", "Africa"),
    "cmr": ("Cameroon", "Africa"),
    "cod": ("Democratic Republic of the Congo", "Africa"),
    "col": ("Colombia", "Americas"),
    "cpv": ("Cape Verde", "Africa"),
    "cri": ("Costa Rica", "Americas"),
    "cub": ("Cuba", "Americas"),
    "deu": ("Germany", "Europe"),
    "esp": ("Spain", "Europe"),
    "fin": ("Finland", "Europe"),
    "fra": ("France", "Europe"),
    "gbr": ("United Kingdom", "Europe"),
    "geo": ("Georgia", "Asia"),
    "gin": ("Guinea", "Africa"),
    "grc": ("Greece", "Europe"),
    "gtm": ("Guatemala", "Americas"),
    "hkg": ("Hong Kong", "Asia"),
    "hnd": ("Honduras", "Americas"),
    "hrv": ("Croatia", "Europe"),
    "hti": ("Haiti", "Americas"),
    "hun": ("Hungary", "Europe"),
    "idn": ("Indonesia", "Asia"),
    "ind": ("India", "Asia"),
    "irl": ("Ireland", "Europe"),
    "irn": ("Iran", "Asia"),
    "irq": ("Iraq", "Asia"),
    "isl": ("Iceland", "Europe"),
    "isr": ("Israel", "Asia"),
    "ita": ("Italy", "Europe"),
    "jam": ("Jamaica", "Americas"),
    "jpn": ("Japan", "Asia"),
    "kaz": ("Kazakhstan", "Asia"),
    "ken": ("Kenya", "Africa"),
    "kgz": ("Kyrgyzstan", "Asia"),
    "khm": ("Cambodia", "Asia"),
    "kor": ("South Korea", "Asia"),
    "lao": ("Laos", "Asia"),
    "lie": ("Liechtenstein", "Europe"),
    "lka": ("Sri Lanka", "Asia"),
    "ltu": ("Lithuania", "Europe"),
    "lux": ("Luxembourg", "Europe"),
    "lva": ("Latvia", "Europe"),
    "mar": ("Morocco", "Africa"),
    "mda": ("Moldova", "Europe"),
    "mex": ("Mexico", "Americas"),
    "mkd": ("North Macedonia", "Europe"),
    "mli": ("Mali", "Africa"),
    "mlt": ("Malta", "Europe"),
    "mmr": ("Myanmar", "Asia"),
    "mne": ("Montenegro", "Europe"),
    "moz": ("Mozambique", "Africa"),
    "mys": ("Malaysia", "Asia"),
    "nam": ("Namibia", "Africa"),
    "nga": ("Nigeria", "Africa"),
    "nic": ("Nicaragua", "Americas"),
    "nld": ("Netherlands", "Europe"),
    "nor": ("Norway", "Europe"),
    "npl": ("Nepal", "Asia"),
    "nzl": ("New Zealand", "Oceania"),
    "pak": ("Pakistan", "Asia"),
    "pan": ("Panama", "Americas"),
    "per": ("Peru", "Americas"),
    "phl": ("Philippines", "Asia"),
    "pol": ("Poland", "Europe"),
    "pri": ("Puerto Rico", "Americas"),
    "pry": ("Paraguay", "Americas"),
    "pse": ("Palestine", "Asia"),
    "qat": ("Qatar", "Asia"),
    "rou": ("Romania", "Europe"),
    "rus": ("Russia", "Asia"),
    "rwa": ("Rwanda", "Africa"),
    "sdn": ("Sudan", "Africa"),
    "sgp": ("Singapore", "Asia"),
    "srb": ("Serbia", "Europe"),
    "svk": ("Slovakia", "Europe"),
    "svn": ("Slovenia", "Europe"),
    "swe": ("Sweden", "Europe"),
    "syr": ("Syria", "Asia"),
    "tcd": ("Chad", "Africa"),
    "tha": ("Thailand", "Asia"),
    "tjk": ("Tajikistan", "Asia"),
    "tur": ("Turkey", "Asia"),
    "twn": ("Taiwan", "Asia"),
    "uga": ("Uganda", "Africa"),
    "ukr": ("Ukraine", "Europe"),
    "ury": ("Uruguay", "Americas"),
    "uzb": ("Uzbekistan", "Asia"),
    "ven": ("Venezuela", "Americas"),
    "vnm": ("Vietnam", "Asia"),
    "yem": ("Yemen", "Asia"),
    "zmb": ("Zambia", "Africa"),
    "zwe": ("Zimbabwe", "Africa"),
}

GEO_RE = re.compile(r'mapsvg:geoViewBox="([^"]+)"')
W_RE = re.compile(r'width="([\d.]+)"')
H_RE = re.compile(r'height="([\d.]+)"')


def main() -> int:
    files = sorted(f for f in os.listdir(MAPS_DIR) if f.endswith(".svg"))
    entries = []
    missing = []
    for f in files:
        code = f[: -len(".svg")]
        if code not in TABLE:
            missing.append(code)
            continue
        name, region = TABLE[code]
        text = open(os.path.join(MAPS_DIR, f), encoding="utf-8").read(4000)
        geo = GEO_RE.search(text)
        w = W_RE.search(text)
        h = H_RE.search(text)
        entries.append(
            {
                "code": code,
                "name": name,
                "region": region,
                "file": f,
                "geoViewBox": geo.group(1) if geo else None,
                "width": float(w.group(1)) if w else None,
                "height": float(h.group(1)) if h else None,
            }
        )
    extra = set(TABLE) - {f[: -len(".svg")] for f in files}
    if missing or extra:
        print("missing files for codes:", missing, file=sys.stderr)
        print("table entries without files:", sorted(extra), file=sys.stderr)
        return 1

    regions = sorted({e["region"] for e in entries})

    def ts_str(s):
        return json.dumps(s, ensure_ascii=False)

    lines = [
        "// Generated from packages/landing/public/maps/*.svg — do not edit by hand.",
        "// Regenerate with scripts/generate-maps.py when SVGs are added or removed.",
        "",
        "export type MapRegion =",
    ]
    lines += [f"  | {ts_str(r)}" for r in regions]
    lines[-1] += ";"
    lines += [
        "",
        "export interface SvgMap {",
        "  /** File stem, also the URL slug: /maps/<code>. */",
        "  code: string;",
        "  name: string;",
        "  region: MapRegion;",
        "  /** File name inside packages/landing/public/maps/. */",
        "  file: string;",
        "  /** mapsvg:geoViewBox — 'minLon minLat maxLon maxLat' (may be null). */",
        "  geoViewBox: string | null;",
        "  width: number | null;",
        "  height: number | null;",
        "}",
        "",
        "export const MAP_REGIONS: readonly MapRegion[] = [",
    ]
    lines += [f"  {ts_str(r)}," for r in regions]
    lines += [
        "];",
        "",
        "export const MAPS: readonly SvgMap[] = [",
    ]
    for e in entries:
        lines.append("  {")
        lines.append(f"    code: {ts_str(e['code'])},")
        lines.append(f"    name: {ts_str(e['name'])},")
        lines.append(f"    region: {ts_str(e['region'])},")
        lines.append(f"    file: {ts_str(e['file'])},")
        lines.append(
            f"    geoViewBox: {ts_str(e['geoViewBox']) if e['geoViewBox'] is not None else 'null'},"
        )
        lines.append(
            f"    width: {e['width'] if e['width'] is not None else 'null'},"
        )
        lines.append(
            f"    height: {e['height'] if e['height'] is not None else 'null'},"
        )
        lines.append("  },")
    lines += ["];", ""]

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"wrote {OUT}: {len(entries)} maps, regions={regions}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
