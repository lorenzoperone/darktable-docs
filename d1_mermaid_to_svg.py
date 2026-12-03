#!/usr/bin/env python3
"""D.1: converte i diagrammi Mermaid lineari di docs/ in SVG inline (senza JS, senza misurazione
dei font: il testo non viene mai tagliato). Gli stili stanno in assets/stylesheets/extra.css
(classi .pipe*), con le variabili del tema Material (chiaro/scuro).

    python d1_mermaid_to_svg.py            # dry-run: elenca i diagrammi trovati
    python d1_mermaid_to_svg.py --apply    # sostituisce i blocchi ```mermaid in-place

Supporta flowchart lineari: nodi ID["testo<br>testo"] o ID{"..."} (rombo = riquadro con bordo
accentato), archi `-->`. Per diagrammi non lineari lascia il blocco Mermaid e lo segnala.
"""
from __future__ import annotations

import argparse
import html
import math
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent / "docs"
NODE_RE = re.compile(r'([A-Za-z][A-Za-z0-9_]*)\s*(\[|\{|\()\s*"(.*?)"\s*(\]|\}|\))', re.S)
EDGE_RE = re.compile(r'([A-Za-z][A-Za-z0-9_]*)\s*(?:\[[^\]]*\]|\{[^}]*\}|\([^)]*\))?\s*-->')
BLOCK_RE = re.compile(r"```mermaid\n(.*?)```\n", re.S)
W, GAP, PAD = 900, 38, 16
CH = 7.0  # larghezza media di un carattere a 14px (stima prudente)
LH = 20


def clean(s: str) -> list[str]:
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"</?[a-z]+>", "", s)
    s = html.unescape(s).replace(" ", " ")
    return [ln.strip() for ln in s.split("\n") if ln.strip()]


def wrap(lines: list[str], maxc: int) -> list[str]:
    out = []
    for ln in lines:
        while len(ln) > maxc:
            cut = ln.rfind(" ", 0, maxc)
            if cut < maxc // 2:
                cut = maxc
            out.append(ln[:cut].strip())
            ln = ln[cut:].strip()
        out.append(ln)
    return out


def parse(body: str):
    nodes, order = {}, []
    for m in NODE_RE.finditer(body):
        nid, kind = m.group(1), m.group(2)
        if nid not in nodes:
            order.append(nid)
        nodes[nid] = (clean(m.group(3)), kind == "{")
    edges = []
    for line in body.splitlines()[1:]:
        ids = re.findall(r'([A-Za-z][A-Za-z0-9_]*)\s*(?:\[".*?"\]|\{".*?"\}|\(".*?"\))?', line.split("-->")[0]) if "-->" in line else []
        parts = [p for p in re.split(r"-->", line)]
        seq = []
        for p in parts:
            m = re.match(r'\s*([A-Za-z][A-Za-z0-9_]*)', p)
            if m:
                seq.append(m.group(1))
        edges += list(zip(seq, seq[1:]))
    if "|" in body.split("\n", 1)[1] and "-->|" in body:
        return None
    if [e for e in edges if e not in list(zip(order, order[1:]))] or len(edges) != len(order) - 1:
        return None
    return [nodes[i] for i in order]


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def svg(nodes, uid: str, label: str) -> str:
    n = len(nodes)
    rows = math.ceil(n / 4)
    per = math.ceil(n / rows)
    chunks = [nodes[i * per:(i + 1) * per] for i in range(rows)]
    parts = []
    y = 10
    prev_bottom = None
    boxes = []  # (x, y, w, h)
    for ri, chunk in enumerate(chunks):
        k = len(chunk)
        bw = (W - 20 - (k - 1) * GAP) / k if len(chunks[0]) == k else (W - 20 - (len(chunks[0]) - 1) * GAP) / len(chunks[0])
        maxc = int((bw - 2 * PAD) / CH)
        wrapped = [wrap(t, maxc) for t, _ in chunk]
        h = max(len(w) for w in wrapped) * LH + 2 * PAD + 14
        total = k * bw + (k - 1) * GAP
        x0 = (W - total) / 2
        for i, ((_, accent), lines) in enumerate(zip(chunk, wrapped)):
            x = x0 + i * (bw + GAP)
            boxes.append((x, y, bw, h))
            parts.append(f'<rect class="pipe-box{" pipe-accent" if accent else ""}" x="{x:.1f}" y="{y}" width="{bw:.1f}" height="{h}" rx="10"/>')
            ty = y + (h - len(lines) * LH) / 2 + LH * 0.72
            for li, ln in enumerate(lines):
                cls = "pipe-t" if li == 0 else "pipe-m"
                parts.append(f'<text class="{cls}" x="{x + bw / 2:.1f}" y="{ty + li * LH:.1f}" text-anchor="middle">{esc(ln)}</text>')
        y += h + 34
    # frecce
    for a, b in zip(boxes, boxes[1:]):
        ax, ay, aw, ah = a
        bx, by, bw_, bh = b
        if abs(ay - by) < 1:  # stessa riga
            cy = ay + ah / 2
            parts.append(f'<path class="pipe-arr" d="M{ax + aw:.1f} {cy:.1f}H{bx - 2:.1f}" marker-end="url(#pa-{uid})"/>')
        else:  # a capo
            sx, sy = ax + aw / 2, ay + ah
            ex, ey = bx + bw_ / 2, by
            my = sy + 17
            parts.append(f'<path class="pipe-arr" d="M{sx:.1f} {sy:.1f}V{my:.1f}H{ex:.1f}V{ey - 2:.1f}" marker-end="url(#pa-{uid})"/>')
    H = y - 34 + 10
    head = (f'<svg class="pipe" viewBox="0 0 {W} {H:.0f}" role="img" aria-label="{esc(label)}">'
            f'<defs><marker id="pa-{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto">'
            f'<path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs>')
    return head + "".join(parts) + "</svg>\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("files", nargs="*")
    a = ap.parse_args()
    files = [Path(f) for f in a.files] or sorted(DOCS.rglob("*.md"))
    done = skipped = 0
    for f in files:
        t = f.read_text()
        if "```mermaid" not in t:
            continue
        cnt = [0]

        def sub(m):
            global done_g
            nodes = parse(m.group(1).strip())
            if nodes is None:
                print(f"  SALTATO (non lineare): {f.relative_to(DOCS.parent)}")
                return m.group(0)
            cnt[0] += 1
            uid = re.sub(r"\W", "", f.stem) + str(cnt[0])
            label = " → ".join(" ".join(n[0]) for n in nodes)[:200]
            return svg(nodes, uid, label)

        new = BLOCK_RE.sub(sub, t)
        if new != t:
            print(f"{'OK ' if a.apply else 'dry'} {f.relative_to(DOCS.parent)} ({cnt[0]})")
            done += cnt[0]
            if a.apply:
                f.write_text(new)
    print(f"{done} diagrammi convertiti")


if __name__ == "__main__":
    main()
