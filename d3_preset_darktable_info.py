#!/usr/bin/env python3
"""D.3: genera un preset di gruppi di moduli darktable allineato alle pagine di darktable.info.

Legge la copia locale del sito (processed/darktable-info-en/, creata da d2_download_site.py) e
costruisce un preset `modulegroups` con due gruppi, come la struttura del sito:

  - Basics  = moduli con pagina in darkroom/basics/
  - Details = moduli con pagina in darkroom/details/
  - pagine modulo fuori da darkroom/ (es. contrast equalizer) → gruppo dedotto dalla sezione
    della pagina "Understanding Modules": "Big 5+1" → Basics, il resto → Details

Ogni nome di modulo e ogni controllo di accesso rapido è verificato sui sorgenti darktable al tag
`extra.dt_source_tag` di mkdocs.yml (cache in indexes/dt-src/, scaricata da GitHub se manca).
Il formato della stringa segue _preset_to_string() di src/libs/modulegroups.c.

Aggiornamento:
    python d2_download_site.py --force      # riscarica il sito
    python d3_preset_darktable_info.py      # rigenera il preset e mostra cosa è cambiato

Se il sito aggiunge una pagina modulo che lo script non conosce, si ferma e chiede di aggiungerla
a PAGE_TO_OPS (o a IGNORE se non è un modulo). Output in presets/:
    darktable-info.dtpreset   da importare in darktable (preferenze > preset > importa)
    darktable-info.json       manifest: moduli per gruppo, pagine sorgente, data di generazione

    --no-search        nasconde la barra di ricerca dei moduli
    --no-quick-access  nasconde il pannello di accesso rapido
    --check            non scrive nulla; esce con codice 1 se il preset andrebbe aggiornato
    --install          scrive il preset in data.db di darktable (chiuso), con backup; lo sostituisce
                       se esiste già. --config DIR per una cartella di configurazione diversa
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "processed" / "darktable-info-en"
OUT = ROOT / "presets"
SEP = "ꬹ"  # separatore di blocchi usato da modulegroups.c ("ꬹ")

# slug della pagina sul sito → operazioni darktable (nome interno del modulo = nome del file sorgente)
PAGE_TO_OPS = {
    "agx": ["agx"],
    "capture-sharpening": ["demosaic"],          # capture sharpening è un'opzione di demosaic
    "chromatic-aberrations": ["cacorrect", "cacorrectrgb"],  # la pagina tratta entrambi i moduli
    "color-balance-rgb": ["colorbalancergb"],
    "color-calibration": ["channelmixerrgb"],
    "crop": ["crop"],
    "exposure": ["exposure"],
    "rotate-and-perspective": ["ashift"],
    "tone-equalizer": ["toneequal"],
    "white-balance": ["temperature"],
    "color-equalizer": ["colorequal"],
    "denoise-profiled": ["denoiseprofile"],
    "diffuse-or-sharpen": ["diffuse"],
    "grain": ["grain"],
    "highlight-reconstruction": ["highlights"],
    "lens-correction": ["lens"],
    "retouch": ["retouch"],
    "vignetting": ["vignette"],
    "watermark": ["watermark"],
    "contrast-equalizer": ["atrous"],
}
# pagine nelle cartelle dei moduli che non corrispondono a un modulo di elaborazione
IGNORE = {
    "snapshot": "strumento della darkroom (snapshots), non un modulo della pipeline",
}
MODULE_DIRS = {"darkroom/basics": "Basics", "darkroom/details": "Details"}
EXTRA_DIRS = ["getting-started/quick-start/modules"]   # pagine modulo fuori da darkroom/
OVERVIEW = "getting-started/quick-start/modules.md"
GROUP_ICON = {"Basics": "basic", "Details": "effect"}  # icone valide: vedi _buttons_get_icon_fct

# controlli di accesso rapido: presi dal preset "workflow: scene-referred" di darktable (macro SQA),
# ramo AgX, perché il sito usa AgX come tone mapper. Esclusi i rami filmic/sigmoid e display-referred.
QA_EXCLUDE_PREFIX = ("filmicrgb/", "sigmoid/", "temperature/")
QA_EXCLUDE = {"colorbalancergb/contrast"}  # solo display-referred (commento nel sorgente)


def dt_source_tag() -> str:
    m = re.search(r"dt_source_tag:\s*[\"']?([\w.\-]+)", (ROOT / "mkdocs.yml").read_text())
    if not m:
        sys.exit("extra.dt_source_tag non trovato in mkdocs.yml")
    return "release-" + m.group(1)


def src(tag: str, rel: str) -> Path | None:
    """File sorgente darktable dalla cache, scaricandolo da GitHub se manca."""
    cache = ROOT / "indexes" / "dt-src" / tag / rel
    if cache.exists():
        return cache
    url = f"https://raw.githubusercontent.com/darktable-org/darktable/{tag}/src/{rel if '/' in rel else 'iop/' + rel}"
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            data = r.read()
    except Exception:
        return None
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_bytes(data)
    return cache


def op_exists(tag: str, op: str) -> bool:
    return any(src(tag, op + ext) for ext in (".c", ".cc"))


def quick_access_ids(tag: str) -> list[str]:
    mg = src(tag, "libs/modulegroups.c")
    if not mg:
        sys.exit("modulegroups.c non disponibile")
    text = mg.read_text()
    block = re.search(r"#define SQA\(is_scene_referred\)(.*?)\n\n", text, re.S)
    if not block:
        sys.exit("macro SQA non trovata in modulegroups.c: il formato del sorgente è cambiato")
    ids = []
    for line in block.group(1).splitlines():
        if re.match(r"\s*/\*", line):        # righe commentate
            continue
        for i in re.findall(r'AM\("([^"]+)"\)', line):
            if i not in ids and not i.startswith(QA_EXCLUDE_PREFIX) and i not in QA_EXCLUDE:
                ids.append(i)
    return ids


def page_meta(path: Path) -> dict:
    fm = path.read_text().split("---", 2)[1]
    get = lambda k: (re.search(rf"^{k}:\s*(.*)$", fm, re.M) or [None, ""])[1].strip().strip('"')
    return {"title": get("title"), "url": get("url"), "lastmod": get("lastmod")}


def overview_groups() -> dict[str, str]:
    """slug → gruppo, dalle sezioni della pagina "Understanding Modules"."""
    res, current = {}, None
    p = SITE / OVERVIEW
    if not p.exists():
        return res
    for line in p.read_text().splitlines():
        h = re.match(r"^##\s+(.*)", line)
        if h:
            current = "Basics" if "Big 5" in h.group(1) else "Details"
            continue
        for url in re.findall(r"\]\((https://darktable\.info/[^)\s]+)", line):
            if current:
                res.setdefault(url.rstrip("/").rsplit("/", 1)[-1], current)
    return res


def collect():
    groups = {"Basics": [], "Details": []}
    sources, unknown = [], []
    ov = overview_groups()
    pages = [(d, g) for d, g in MODULE_DIRS.items()] + [(d, None) for d in EXTRA_DIRS]
    for d, g in pages:
        for f in sorted((SITE / d).glob("*.md")):
            slug = f.stem
            if slug in IGNORE:
                continue
            if slug not in PAGE_TO_OPS:
                unknown.append(f"{d}/{slug}")
                continue
            grp = g or ov.get(slug, "Details")
            for op in PAGE_TO_OPS[slug]:
                if op not in groups[grp]:
                    groups[grp].append(op)
            sources.append({"page": f"{d}/{slug}", "group": grp, "ops": PAGE_TO_OPS[slug], **page_meta(f)})
    return groups, sources, unknown


def build_string(groups, qa_ids, show_search, show_qa) -> str:
    in_groups = {op for ops in groups.values() for op in ops}
    qa = [i for i in qa_ids if i.split("/")[0] in in_groups]
    s = f"{int(show_search)}|0"                       # show_search | full_active
    s += f"{SEP}{int(show_qa)}||" + "".join(f"|{i}" for i in qa)
    for name, ops in groups.items():
        s += f"{SEP}{name}|{GROUP_ICON[name]}|" + "".join(f"|{op}" for op in ops)
    return s, qa


def parse_string(s):
    """Rilettura con la stessa logica di _preset_from_string(): controllo di coerenza."""
    gr = s.split(SEP)
    qa = gr[1].split("|")[3:]
    groups = {}
    for blk in gr[2:]:
        p = blk.split("|")
        assert len(p) > 2, blk
        groups[p[0]] = p[3:]
    return qa, groups


def dtpreset_xml(name: str, desc: str, params: bytes) -> str:
    big = "340282346638528859811704183484516925440.000000"
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n<darktable_preset version="1.0">\n<preset>\n'
        f"<name>{name}</name>\n<description>{desc}</description>\n"
        "<operation>modulegroups</operation>\n"
        f"<op_params>{params.hex()}</op_params>\n<op_version>1</op_version>\n"
        "<enabled>1</enabled>\n<autoapply>0</autoapply>\n<model>%</model>\n<maker>%</maker>\n<lens>%</lens>\n"
        f"<iso_min>0.000000</iso_min>\n<iso_max>{big}</iso_max>\n"
        f"<exposure_min>0.000000</exposure_min>\n<exposure_max>{big}</exposure_max>\n"
        f"<aperture_min>0.000000</aperture_min>\n<aperture_max>{big}</aperture_max>\n"
        "<focal_length_min>0</focal_length_min>\n<focal_length_max>1000</focal_length_max>\n"
        "<blendop_params></blendop_params>\n<blendop_version>0</blendop_version>\n"
        "<multi_priority>0</multi_priority>\n<multi_name>(null)</multi_name>\n"
        "<multi_name_hand_edited>0</multi_name_hand_edited>\n"
        "<filter>0</filter>\n<def>0</def>\n<format>0</format>\n</preset>\n</darktable_preset>\n"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--name", default="darktable.info")
    ap.add_argument("--no-search", action="store_true")
    ap.add_argument("--no-quick-access", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--install", action="store_true")
    ap.add_argument("--config", default="~/.config/darktable")
    a = ap.parse_args()

    if not SITE.exists():
        sys.exit(f"{SITE} non esiste: esegui prima d2_download_site.py")
    tag = dt_source_tag()
    groups, sources, unknown = collect()
    if unknown:
        print("Pagine modulo nuove o non mappate (aggiungile a PAGE_TO_OPS o IGNORE):")
        for u in unknown:
            print("  -", u)
        sys.exit(2)

    missing = [op for ops in groups.values() for op in ops if not op_exists(tag, op)]
    if missing:
        sys.exit(f"Moduli inesistenti nei sorgenti {tag}: {', '.join(missing)}")

    qa_ids = quick_access_ids(tag)
    s, qa = build_string(groups, qa_ids, not a.no_search, not a.no_quick_access)
    rq, rg = parse_string(s)
    assert rq == qa and rg == groups, "la rilettura del preset non coincide"

    manifest = {
        "name": a.name,
        "dt_source": tag,
        "site_lastmod": max((x["lastmod"] for x in sources), default=""),
        "groups": groups,
        "quick_access": qa,
        "show_search": not a.no_search,
        "show_quick_access": not a.no_quick_access,
        "pages": sources,
    }
    mpath = OUT / "darktable-info.json"
    old = json.loads(mpath.read_text()) if mpath.exists() else None
    same = old and {k: old.get(k) for k in ("groups", "quick_access", "show_search", "show_quick_access", "dt_source")} == \
        {k: manifest[k] for k in ("groups", "quick_access", "show_search", "show_quick_access", "dt_source")}

    for g, ops in groups.items():
        print(f"{g:8} ({len(ops)}): {', '.join(ops)}")
    print(f"accesso rapido ({len(qa)}): {', '.join(qa)}")
    if old and not same:
        for g in groups:
            add = [o for o in groups[g] if o not in old["groups"].get(g, [])]
            rem = [o for o in old["groups"].get(g, []) if o not in groups[g]]
            if add or rem:
                print(f"  {g}: +{add} -{rem}")
    if a.check:
        print("aggiornato" if same else "DA AGGIORNARE")
        sys.exit(0 if same else 1)
    if same:
        print("Nessuna modifica rispetto al preset esistente.")
        generated = old.get("generated", dt.date.today().isoformat())
    else:
        OUT.mkdir(exist_ok=True)
        generated = manifest["generated"] = dt.date.today().isoformat()
    desc = (f"Gruppi di moduli allineati a darktable.info (CC BY-SA 4.0), generato il {generated} "
            f"da d3_preset_darktable_info.py; moduli verificati su darktable {tag}")
    if not same:
        (OUT / "darktable-info.dtpreset").write_text(dtpreset_xml(a.name, desc, s.encode()))
        mpath.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        print(f"Scritto {OUT / 'darktable-info.dtpreset'}")
    if a.install:
        install(Path(a.config).expanduser(), a.name, desc, s.encode())


def install(config: Path, name: str, desc: str, params: bytes):
    """Scrive (o sostituisce) il preset nella tabella presets di data.db, come fa l'import di darktable."""
    import shutil
    import sqlite3
    import subprocess

    db = config / "data.db"
    if not db.exists():
        sys.exit(f"{db} non esiste")
    if subprocess.run(["pgrep", "-x", "darktable"], capture_output=True).returncode == 0:
        sys.exit("darktable è aperto: chiudilo e rilancia con --install")
    bak = db.with_name(f"data.db-pre-d3-{dt.datetime.now():%Y%m%d%H%M%S}")
    shutil.copy2(db, bak)
    big = 3.4028234663852886e38
    con = sqlite3.connect(db)
    with con:
        con.execute(
            "INSERT OR REPLACE INTO presets (name, description, operation, op_version, op_params, enabled,"
            " blendop_params, blendop_version, multi_priority, multi_name, multi_name_hand_edited,"
            " model, maker, lens, iso_min, iso_max, exposure_min, exposure_max, aperture_min, aperture_max,"
            " focal_length_min, focal_length_max, writeprotect, autoapply, filter, def, format)"
            " VALUES (?, ?, 'modulegroups', 1, ?, 1, X'', 0, 0, '(null)', 0, '%', '%', '%',"
            " 0, ?, 0, ?, 0, ?, 0, 1000, 0, 0, 0, 0, 0)",
            (name, desc, params, big, big, big))
    row = con.execute("SELECT op_params FROM presets WHERE operation='modulegroups' AND name=?", (name,)).fetchone()
    con.close()
    assert row and bytes(row[0]) == params, "verifica della scrittura fallita"
    print(f"Installato in {db} (backup: {bak.name}). In darkroom scegli «{name}» dal menu dei gruppi di moduli.")


if __name__ == "__main__":
    main()
