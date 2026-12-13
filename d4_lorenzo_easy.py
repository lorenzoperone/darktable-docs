#!/usr/bin/env python3
"""J.14: pacchetto di configurazione «Lorenzo easy» per darktable.

Versione adattata di DT Pro di darktable.info (CC BY-SA 4.0; tema GPLv3) per la
tastiera italiana e allineata alla scheda stampabile delle scorciatoie:

  presets/lorenzo-easy/
    Lorenzo easy.dtpreset          gruppi di moduli (generato qui da d3: Basics/Details
                                   di darktable.info + accesso rapido AgX, sorgenti 5.6.2)
    shortcutsrc-lorenzo-easy.txt   scorciatoie (solo darkroom; si importano, il resto resta)
    themes/Lorenzo-easy.css        tema scuro con la lettera della scorciatoia sui moduli
    themes/lorenzo-easy-*.css|svg  base darktable.css 5.6.2, icone delle lettere
    LEGGIMI.txt, LICENZE.txt

Uso:
    python d4_lorenzo_easy.py              # rigenera il .dtpreset e lo zip della guida
    python d4_lorenzo_easy.py --install    # in più installa in ~/.config/darktable (darktable chiuso)

Lo zip va in docs/esercizi/kit/lorenzo-easy.zip.
"""
from __future__ import annotations

import argparse
import datetime as dt
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import d3_preset_darktable_info as d3

ROOT = Path(__file__).resolve().parent
PKG = ROOT / "presets" / "lorenzo-easy"
ZIP = ROOT / "docs" / "esercizi" / "kit" / "lorenzo-easy.zip"
NAME = "Lorenzo easy"
THEME = "Lorenzo-easy"
SHORTCUTS = PKG / "shortcutsrc-lorenzo-easy.txt"
# righe DT Pro sostituite o tolte in Lorenzo easy (da rimuovere da una shortcutsrc già DT Pro)
DTPRO_OLD = {
    "f;horizontal=iop/exposure/black level correction", "f;scroll=iop/exposure/black level correction",
    "g;vertical=iop/exposure/exposure", "g;left=iop/exposure;reset",
    "e;horizontal=iop/colorbalancergb/global vibrance", "e;vertical=iop/colorbalancergb/hue shift",
    "t;left=iop/cacorrectrgb;reset",
    "y=iop/retouch", "y;left=iop/retouch;reset", "y;middle=iop/retouch/tools/activate healing tool",
    "y;vertical=iop/retouch/shapes",
}


def build_preset() -> tuple[str, bytes]:
    tag = d3.dt_source_tag()
    groups, _sources, unknown = d3.collect()
    if unknown:
        sys.exit(f"pagine darktable.info non mappate in d3: {unknown}")
    s, _qa = d3.build_string(groups, d3.quick_access_ids(tag), True, True)
    desc = (f"Lorenzo easy: gruppi di moduli da darktable.info (CC BY-SA 4.0), adattato; "
            f"moduli verificati su darktable {tag}; generato il {dt.date.today().isoformat()}")
    (PKG / f"{NAME}.dtpreset").write_text(d3.dtpreset_xml(NAME, desc, s.encode()))
    return desc, s.encode()


def build_zip():
    ZIP.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(PKG.rglob("*")):
            if f.is_file() and f.name != ".DS_Store":
                z.write(f, f"lorenzo-easy/{f.relative_to(PKG)}")
    print(f"zip: {ZIP.relative_to(ROOT)} ({ZIP.stat().st_size // 1024} KB)")


def set_rc(rc: Path, key: str, value: str):
    lines = rc.read_text().splitlines()
    out, done = [], False
    for l in lines:
        if l.startswith(key + "="):
            out.append(f"{key}={value}")
            done = True
        else:
            out.append(l)
    if not done:
        out.append(f"{key}={value}")
    rc.write_text("\n".join(out) + "\n")


def install(config: Path, desc: str, params: bytes):
    if subprocess.run(["pgrep", "-x", "darktable"], capture_output=True).returncode == 0:
        sys.exit("darktable è aperto: chiudilo e rilancia con --install")
    stamp = dt.datetime.now().strftime("%Y%m%d%H%M%S")
    bak = config / f"backup-pre-lorenzo-easy-{stamp}"
    bak.mkdir()
    for f in ("darktablerc", "shortcutsrc", "data.db"):
        if (config / f).exists():
            shutil.copy2(config / f, bak / f)
    if (config / "themes").exists():
        shutil.copytree(config / "themes", bak / "themes")

    # 1. preset dei gruppi di moduli (stessa scrittura di d3 --install, con backup proprio)
    d3.install(config, NAME, desc, params)

    # 2. scorciatoie: toglie le righe DT Pro superate, aggiunge quelle di Lorenzo easy
    sc = config / "shortcutsrc"
    cur = sc.read_text().splitlines() if sc.exists() else []
    new = [l for l in SHORTCUTS.read_text().splitlines() if l.strip()]
    keys_new = {l.split("=", 1)[0] for l in new}
    kept = []
    for l in cur:
        if l in DTPRO_OLD:
            continue
        k, _, action = l.partition("=")
        # stessa combinazione già ridefinita da Lorenzo easy su un modulo o un pannello
        if k in keys_new and not action.startswith("disabled;") and l not in new \
                and (action.startswith("iop/") or action.startswith("lib/modulegroups")
                     or action.startswith("global/panels") or action.startswith("global/switch views")):
            continue
        kept.append(l)
    for l in new:
        if l not in kept:
            kept.append(l)
    sc.write_text("\n".join(kept) + "\n")

    # 3. tema
    shutil.copytree(PKG / "themes", config / "themes", dirs_exist_ok=True)
    rc = config / "darktablerc"
    set_rc(rc, "ui_last/theme", THEME)
    set_rc(rc, "plugins/darkroom/modulegroups_preset", NAME)
    print(f"installato: preset «{NAME}», scorciatoie ({len(new)} righe), tema {THEME}. Backup: {bak.name}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--install", action="store_true")
    ap.add_argument("--config", default="~/.config/darktable")
    a = ap.parse_args()
    desc, params = build_preset()
    build_zip()
    if a.install:
        install(Path(a.config).expanduser(), desc, params)


if __name__ == "__main__":
    main()
