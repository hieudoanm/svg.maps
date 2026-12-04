#!/usr/bin/env python3
"""Generate packages/data/src/maps.ts by scanning
packages/landing/public/maps/<region>/<group>/<code>.svg
(world/ files sit directly under world/).
Region and group come from the folder path; names come from NAMES below."""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAPS_DIR = os.path.join(ROOT, "packages/landing/public/maps")
OUT = os.path.join(ROOT, "packages/data/src/maps.ts")

# Top-level folder name -> catalog region
FOLDERS = {
    "africa": "Africa",
    "americas": "Americas",
    "asia": "Asia",
    "europe": "Europe",
    "oceania": "Oceania",
    "world": "World",
}

# Subregion folder slug -> display name (world/ has no subregion level)
GROUPS = {
    "northern-africa": "Northern Africa",
    "western-africa": "Western Africa",
    "middle-africa": "Middle Africa",
    "eastern-africa": "Eastern Africa",
    "southern-africa": "Southern Africa",
    "north-america": "North America",
    "central-america": "Central America",
    "caribbean": "Caribbean",
    "south-america": "South America",
    "western-asia": "Western Asia",
    "central-asia": "Central Asia",
    "southern-asia": "Southern Asia",
    "south-eastern-asia": "South-Eastern Asia",
    "eastern-asia": "Eastern Asia",
    "northern-asia": "Northern Asia",
    "northern-europe": "Northern Europe",
    "western-europe": "Western Europe",
    "eastern-europe": "Eastern Europe",
    "southern-europe": "Southern Europe",
    "australia-new-zealand": "Australia & New Zealand",
    "melanesia": "Melanesia",
    "micronesia": "Micronesia",
    "polynesia": "Polynesia",
}

# code -> display name
NAMES = {
    "abw": "Aruba",
    "afg": "Afghanistan",
    "africa": "Africa",
    "ago": "Angola",
    "aia": "Anguilla",
    "alb": "Albania",
    "and": "Andorra",
    "are": "United Arab Emirates",
    "arg": "Argentina",
    "arm": "Armenia",
    "asm": "American Samoa",
    "atg": "Antigua & Barbuda",
    "aus": "Australia",
    "aut": "Austria",
    "aze": "Azerbaijan",
    "bdi": "Burundi",
    "bel": "Belgium",
    "ben": "Benin",
    "bes": "Bonaire, Sint Eustatius & Saba",
    "bfa": "Burkina Faso",
    "bgd": "Bangladesh",
    "bgr": "Bulgaria",
    "bhr": "Bahrain",
    "bhs": "Bahamas",
    "bih": "Bosnia and Herzegovina",
    "blm": "Saint Barthélemy",
    "blr": "Belarus",
    "blz": "Belize",
    "bmu": "Bermuda",
    "bol": "Bolivia",
    "bra": "Brazil",
    "brb": "Barbados",
    "brn": "Brunei",
    "btn": "Bhutan",
    "bwa": "Botswana",
    "caf": "Central African Republic",
    "can": "Canada",
    "cck": "Cocos (Keeling) Islands",
    "che": "Switzerland",
    "chl": "Chile",
    "chn": "China",
    "civ": "Côte d'Ivoire",
    "cmr": "Cameroon",
    "cod": "Democratic Republic of the Congo",
    "cog": "Republic of the Congo",
    "col": "Colombia",
    "com": "Comoros",
    "cpv": "Cape Verde",
    "cri": "Costa Rica",
    "cub": "Cuba",
    "cuw": "Curaçao",
    "cym": "Cayman Islands",
    "cyp": "Cyprus",
    "cze": "Czechia",
    "deu": "Germany",
    "dji": "Djibouti",
    "dma": "Dominica",
    "dnk": "Denmark",
    "dom": "Dominican Republic",
    "dza": "Algeria",
    "ecu": "Ecuador",
    "egy": "Egypt",
    "eri": "Eritrea",
    "esp": "Spain",
    "est": "Estonia",
    "eth": "Ethiopia",
    "fin": "Finland",
    "flk": "Falkland Islands",
    "fra": "France",
    "fro": "Faroe Islands",
    "gab": "Gabon",
    "gbr": "United Kingdom",
    "geo": "Georgia",
    "gha": "Ghana",
    "gin": "Guinea",
    "glp": "Guadeloupe",
    "gmb": "Gambia",
    "gnb": "Guinea-Bissau",
    "gnq": "Equatorial Guinea",
    "grc": "Greece",
    "grd": "Grenada",
    "grl": "Greenland",
    "gtm": "Guatemala",
    "guf": "French Guiana",
    "gum": "Guam",
    "guy": "Guyana",
    "hkg": "Hong Kong",
    "hnd": "Honduras",
    "hrv": "Croatia",
    "hti": "Haiti",
    "hun": "Hungary",
    "idn": "Indonesia",
    "ind": "India",
    "irl": "Ireland",
    "irn": "Iran",
    "irq": "Iraq",
    "isl": "Iceland",
    "isr": "Israel",
    "ita": "Italy",
    "jam": "Jamaica",
    "jor": "Jordan",
    "jpn": "Japan",
    "kaz": "Kazakhstan",
    "ken": "Kenya",
    "kgz": "Kyrgyzstan",
    "khm": "Cambodia",
    "kna": "Saint Kitts & Nevis",
    "kor": "South Korea",
    "kwt": "Kuwait",
    "lao": "Laos",
    "lbn": "Lebanon",
    "lbr": "Liberia",
    "lby": "Libya",
    "lca": "Saint Lucia",
    "lie": "Liechtenstein",
    "lka": "Sri Lanka",
    "lso": "Lesotho",
    "ltu": "Lithuania",
    "lux": "Luxembourg",
    "lva": "Latvia",
    "mar": "Morocco",
    "mda": "Moldova",
    "mdg": "Madagascar",
    "mdv": "Maldives",
    "mex": "Mexico",
    "mkd": "North Macedonia",
    "mli": "Mali",
    "mlt": "Malta",
    "mmr": "Myanmar",
    "mne": "Montenegro",
    "mng": "Mongolia",
    "mnp": "Northern Mariana Islands",
    "moz": "Mozambique",
    "mrt": "Mauritania",
    "msr": "Montserrat",
    "mtq": "Martinique",
    "mus": "Mauritius",
    "mwi": "Malawi",
    "mys": "Malaysia",
    "nam": "Namibia",
    "ner": "Niger",
    "nga": "Nigeria",
    "nic": "Nicaragua",
    "nld": "Netherlands",
    "nor": "Norway",
    "npl": "Nepal",
    "nzl": "New Zealand",
    "omn": "Oman",
    "pak": "Pakistan",
    "pan": "Panama",
    "per": "Peru",
    "phl": "Philippines",
    "pol": "Poland",
    "pri": "Puerto Rico",
    "prk": "North Korea",
    "prt": "Portugal",
    "pry": "Paraguay",
    "pse": "Palestine",
    "pyf": "French Polynesia",
    "qat": "Qatar",
    "rou": "Romania",
    "rus": "Russia",
    "rwa": "Rwanda",
    "sau": "Saudi Arabia",
    "sdn": "Sudan",
    "sen": "Senegal",
    "sgp": "Singapore",
    "shn": "Saint Helena",
    "sjm": "Svalbard",
    "slb": "Solomon Islands",
    "sle": "Sierra Leone",
    "slv": "El Salvador",
    "smr": "San Marino",
    "som": "Somalia",
    "spm": "Saint Pierre and Miquelon",
    "srb": "Serbia",
    "ssd": "South Sudan",
    "stp": "Sao Tome and Principe",
    "sur": "Suriname",
    "svk": "Slovakia",
    "svn": "Slovenia",
    "swe": "Sweden",
    "swz": "Eswatini",
    "syc": "Seychelles",
    "syr": "Syria",
    "tca": "Turks & Caicos",
    "tcd": "Chad",
    "tgo": "Togo",
    "tha": "Thailand",
    "tjk": "Tajikistan",
    "tkm": "Turkmenistan",
    "tls": "Timor-Leste",
    "tto": "Trinidad & Tobago",
    "tun": "Tunisia",
    "tur": "Turkey",
    "twn": "Taiwan",
    "tza": "Tanzania",
    "uga": "Uganda",
    "ukr": "Ukraine",
    "ury": "Uruguay",
    "uzb": "Uzbekistan",
    "vat": "Vatican City",
    "vct": "Saint Vincent & Grenadines",
    "ven": "Venezuela",
    "vgb": "British Virgin Islands",
    "vir": "U.S. Virgin Islands",
    "vnm": "Vietnam",
    "world": "World",
    "wsm": "Samoa",
    "xkx": "Kosovo",
    "yem": "Yemen",
    "zaf": "South Africa",
    "zmb": "Zambia",
    "zwe": "Zimbabwe",
}

def parse_svg(path):
    head = open(path, encoding="utf-8", errors="ignore").read(4000)
    geo = re.search(r'mapsvg:geoViewBox="([^"]+)"', head)
    vb = re.search(r'viewBox="([^"]+)"', head)
    svg_tag = re.search(r"<svg\b[^>]*>", head, re.S)
    attrs = svg_tag.group(0) if svg_tag else ""
    w = h = None
    m = re.search(r'(?<![-\w])width="([\d.]+)"', attrs)
    if m: w = float(m.group(1))
    m = re.search(r'(?<![-\w])height="([\d.]+)"', attrs)
    if m: h = float(m.group(1))
    if (w is None or h is None) and vb:
        parts = vb.group(1).split()
        if len(parts) == 4:
            w = w if w is not None else float(parts[2])
            h = h if h is not None else float(parts[3])
    return (geo.group(1) if geo else None), w, h


def main():
    entries = []
    for folder, region in FOLDERS.items():
        d = os.path.join(MAPS_DIR, folder)
        for dirpath, _dirs, files in os.walk(d):
            for fn in sorted(files):
                if not fn.endswith(".svg"):
                    continue
                rel = os.path.relpath(os.path.join(dirpath, fn), MAPS_DIR)
                parts = rel.split(os.sep)
                code = fn[:-4]
                name = NAMES.get(code)
                if name is None:
                    sys.exit(f"no display name for {rel} — add it to NAMES")
                group = None
                if len(parts) == 3:
                    group = GROUPS.get(parts[1])
                    if group is None:
                        sys.exit(f"unknown group folder {parts[1]} in {rel}")
                elif len(parts) != 2:
                    sys.exit(f"unexpected depth for {rel}")
                geo, w, h = parse_svg(os.path.join(dirpath, fn))
                entries.append(
                    (code, name, region, group, rel.replace(os.sep, "/"), geo, w, h)
                )
    entries.sort(key=lambda e: (e[2], e[3] or "", e[1].lower()))

    out = [
        "// Generated from packages/landing/public/maps/<region>/<group>/<code>.svg",
        "// — do not edit by hand. Regenerate with scripts/generate-maps.py",
        "// when SVGs are added, removed, or moved between folders.",
        "",
        'export type MapRegion =',
        '  | "Africa"',
        '  | "Americas"',
        '  | "Asia"',
        '  | "Europe"',
        '  | "Oceania"',
        '  | "World";',
        "",
        "export interface SvgMap {",
        "  /** File stem, also the URL slug: /maps/<code>/. */",
        "  code: string;",
        "  name: string;",
        "  region: MapRegion;",
        "  /** Subregion folder name (null for world/ continent maps). */",
        "  group: string | null;",
        "  /** Path inside packages/landing/public/maps/. */",
        "  file: string;",
        "  /** mapsvg:geoViewBox — 'minLon minLat maxLon maxLat' (null for amCharts maps). */",
        "  geoViewBox: string | null;",
        "  width: number | null;",
        "  height: number | null;",
        "}",
        "",
        "export const MAP_REGIONS: readonly MapRegion[] = [",
        '  "Africa",',
        '  "Americas",',
        '  "Asia",',
        '  "Europe",',
        '  "Oceania",',
        '  "World",',
        "];",
        "",
        "export const MAPS: readonly SvgMap[] = [",
    ]
    for code, name, region, group, file, geo, w, h in entries:
        geo_s = f'"{geo}"' if geo else "null"
        g_s = f'"{group}"' if group else "null"
        w_s = repr(w) if w is not None else "null"
        h_s = repr(h) if h is not None else "null"
        out += [
            "  {",
            f'    code: "{code}",',
            f'    name: "{name}",',
            f'    region: "{region}",',
            f"    group: {g_s},",
            f'    file: "{file}",',
            f"    geoViewBox: {geo_s},",
            f"    width: {w_s},",
            f"    height: {h_s},",
            "  },",
        ]
    out += ["]", ""]
    open(OUT, "w").write("\n".join(out))
    print(f"wrote {OUT}: {len(entries)} maps")


if __name__ == "__main__":
    main()

