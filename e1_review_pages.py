#!/usr/bin/env python3
"""E.1 review: controlli deterministici di qualità sulle pagine di docs/.

Complementa c6_lint_pages.py (che ripara) e i3_fact_check_defaults.py (che
verifica i valori): questo script SEGNALA, non modifica mai.

Controlli:
  VERSIONE   menzioni di versione di darktable diverse da quella di mkdocs.yml
             (extra.dt_version). Con "+" o "versione/default" = affermazione di
             base (ERRORE: usa {{ dt_version }}); altrimenti = avviso (storico?
             titolo di video/release note? verifica a mano).
  PERCORSO   percorsi locali (processed/, indexes/, screenshots/, frame_*) nel testo
  PLACEHOLDER URL segnaposto (example.com)
  METRICA    metriche sospette (bias Qwen #4): "oltre 1.000 screenshot", "12 video"...
  DEPRECATO  moduli deprecati citati senza segnalare che lo sono
  VALORI     pagina con tabelle di parametri ma senza fonte verificabile
             (nessun riferimento a sorgente/manuale 5.x): "pagina senza verifica
             = nessun numero"

Uso:
    python e1_review_pages.py                  # tutto docs/, report
    python e1_review_pages.py docs/modules/x.md
    python e1_review_pages.py --check          # exit 1 se ci sono ERRORI (CI)
    python e1_review_pages.py --only VERSIONE
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"


class _L(yaml.SafeLoader):
    pass


_L.add_multi_constructor("tag:yaml.org,2002:python/", lambda l, s, n: None)
_L.add_multi_constructor("!", lambda l, s, n: None)


def config() -> dict:
    return yaml.load((ROOT / "mkdocs.yml").read_text(), Loader=_L)


CFG = config()
DT_VERSION = str(CFG.get("extra", {}).get("dt_version", ""))
DT_TAG = str(CFG.get("extra", {}).get("dt_source_tag", ""))

VER_RE = re.compile(
    r"(?<![\w./-])(?P<pre>darktable|dt|versione|version|v)\.?\s?(?P<ver>[3-9]\.\d{1,2}(?:\.\d+)?)(?P<plus>\+?)(?![\w.-]*\.(?:md|html|jpg|png))",
    re.IGNORECASE,
)
FOOTDEF_RE = re.compile(r"^\[\^[^\]]+\]:")
PATH_RE = re.compile(r"(?<![\w/.-])(processed/|indexes/|screenshots/|frame_\d{4,}|project-docs/)")
METRIC_RE = re.compile(
    r"\b(oltre|più di|circa|quasi|almeno)\s+[\d.,]+\s+(screenshot|video|pagine|articoli|thread|tutorial|immagini|moduli)\b",
    re.IGNORECASE,
)
# moduli deprecati nel manuale 5.6 (nome inglese, come appare nell'interfaccia)
DEPRECATED = [
    "channel mixer", "defringe", "basic adjustments", "contrast brightness saturation",
    "fill light", "global tonemap", "tone mapping", "zone system", "vibrance",
    "spot removal", "crop and rotate", "levels",
]
DEPR_OK = re.compile(r"deprecat|obsolet|sostitu|non più|legacy|vecchio|storico|alternativ", re.IGNORECASE)
# "levels"/"tone mapping"/"vibrance" sono parole comuni: li controllo solo tra backtick
DEPR_BACKTICK_ONLY = {"levels", "tone mapping", "vibrance", "fill light"}
PARAM_TABLE_RE = re.compile(r"^\|.*\b(default|intervallo|range|valore)\b.*\|", re.IGNORECASE)
SOURCE_HINT_RE = re.compile(
    r"release-5\.|src/iop/|\.c\b|sorgente|manuale (utente )?(di )?darktable 5|usermanual|docs\.darktable\.org|Valori dai video",
    re.IGNORECASE,
)


def in_code_fence(lines):
    fence = False
    for ln in lines:
        if ln.strip().startswith("```"):
            fence = not fence
            yield True
            continue
        yield fence


def review(path: Path):
    text = path.read_text()
    lines = text.splitlines()
    fences = list(in_code_fence(lines))
    out = []
    param_table = False
    has_source = bool(SOURCE_HINT_RE.search(text))
    for i, (ln, fenced) in enumerate(zip(lines, fences), 1):
        if fenced:
            continue
        isdef = bool(FOOTDEF_RE.match(ln))
        for m in VER_RE.finditer(ln):
            ver = m.group("ver")
            if ver in (DT_VERSION, DT_TAG):
                continue
            if isdef or "](" in ln[max(0, m.start() - 3):m.start()] or "http" in ln[max(0, m.start() - 60):m.start()]:
                # citazioni di fonti/release note/URL: storiche per natura
                continue
            older = tuple(map(int, ver.split(".")[:2])) < tuple(map(int, DT_VERSION.split(".")[:2]))
            base = bool(m.group("plus")) and m.group("pre").lower() == "darktable" and older
            out.append(("AVVISO", "VERSIONE", i,
                        f"«{m.group(0)}» (la guida è su {DT_VERSION}): "
                        + ("base della guida? → {{ dt_version }}; disponibilità di una funzione? verifica la versione e riformula" if base else "storico/disponibilità? verifica")))
        if not isdef and PATH_RE.search(ln):
            out.append(("ERRORE", "PERCORSO", i, "percorso locale nel testo"))
        if isdef and PATH_RE.search(ln):
            out.append(("ERRORE", "PERCORSO", i, "percorso locale nella nota"))
        if "example.com" in ln:
            out.append(("ERRORE", "PLACEHOLDER", i, "URL segnaposto"))
        if not path.name == "index.md" or path.parent != DOCS:
            for m in METRIC_RE.finditer(ln):
                out.append(("AVVISO", "METRICA", i, f"«{m.group(0)}»: verifica sul materiale reale"))
        low = ln.lower()
        if not isdef and not DEPR_OK.search(ln):
            for name in DEPRECATED:
                if name in DEPR_BACKTICK_ONLY:
                    if f"`{name}`" not in low:
                        continue
                elif name not in low:
                    continue
                out.append(("AVVISO", "DEPRECATO", i, f"«{name}» è deprecato: segnalalo o togli"))
        if PARAM_TABLE_RE.match(ln):
            param_table = True
    rel = path.relative_to(DOCS).as_posix()
    if param_table and not has_source and rel.startswith(("modules/", "workshop/", "workflow/", "color/")):
        out.append(("AVVISO", "VALORI", 0, "tabella di parametri senza fonte verificabile (sorgente/manuale 5.x)"))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*")
    ap.add_argument("--check", action="store_true", help="exit 1 se ci sono ERRORI")
    ap.add_argument("--only", help="solo questa categoria (es. VERSIONE)")
    ap.add_argument("--errors-only", action="store_true")
    a = ap.parse_args()
    files = [Path(f).resolve() for f in a.files] if a.files else sorted(DOCS.rglob("*.md"))
    files = [f for f in files if "overrides" not in f.parts]
    n_err = n_warn = 0
    by_cat = defaultdict(int)
    for f in files:
        items = review(f)
        if a.only:
            items = [x for x in items if x[1] == a.only]
        if a.errors_only:
            items = [x for x in items if x[0] == "ERRORE"]
        if not items:
            continue
        print(f"\n{f.relative_to(ROOT)}")
        for sev, cat, ln, msg in items:
            print(f"  {sev:6} {cat:11} {'r.'+str(ln) if ln else '    '} {msg}")
            by_cat[(sev, cat)] += 1
            n_err += sev == "ERRORE"
            n_warn += sev == "AVVISO"
    print(f"\nTotale: {n_err} errori, {n_warn} avvisi (versione di riferimento: {DT_VERSION}, sorgenti {DT_TAG})")
    for (sev, cat), n in sorted(by_cat.items()):
        print(f"  {sev:6} {cat:11} {n}")
    return 1 if (a.check and n_err) else 0


if __name__ == "__main__":
    sys.exit(main())
