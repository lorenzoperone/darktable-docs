#!/usr/bin/env python3
"""Divide il PDF del manuale darktable in un file markdown per modulo di elaborazione.

Usa i segnalibri del PDF (sezione "processing modules") per i confini di pagina.
Richiede pymupdf (venv separato: python3 -m venv /tmp/pdfenv && /tmp/pdfenv/bin/pip install pymupdf).
Nota: pymupdf4llm con pages=[...] restituisce pagine vuote su questo PDF; qui si usa get_text.
Uso: /tmp/pdfenv/bin/python3 i7_split_manual.py [cartella-manuale]
"""
import re, sys, pathlib, pymupdf

base = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "processed/darktable-usermanual-en-5.6")
doc = pymupdf.open(base / "darktable_user_manual.pdf")
toc = doc.get_toc()
out = base / "modules"
out.mkdir(exist_ok=True)

def children(i):
    n = 0
    for l, t, p in toc[i + 1:]:
        if l <= 2:
            break
        n += l == 3
    return n

# la sezione con più moduli figli (capitolo "module reference")
start = max((i for i, (l, t, p) in enumerate(toc) if l == 2 and t.lower() == "processing modules"), key=children)
mods = []
for i in range(start + 1, len(toc)):
    l, t, p = toc[i]
    if l <= 2:
        end_page = p
        break
    if l == 3:
        mods.append([t, p])
for k, m in enumerate(mods):
    m.append(mods[k + 1][1] if k + 1 < len(mods) else end_page)

index = []
for title, p0, p1 in mods:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    last = max(p0, p1)  # pagina di fine inclusa (i moduli possono condividere la pagina)
    pages = list(range(p0 - 1, last))
    md = "\n".join(doc[n].get_text("text", sort=True) for n in pages)
    md = re.sub(r"\n{3,}", "\n\n", md)
    (out / f"{slug}.md").write_text(f"# {title}\n\n(pagine PDF {p0}-{last})\n\n{md}")
    index.append({"title": title, "slug": slug, "pages": [p0, last], "chars": len(md)})
    print(slug, p0, last, len(md), flush=True)

import json
(out / "_index.json").write_text(json.dumps(index, indent=1, ensure_ascii=False))
