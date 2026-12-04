#!/usr/bin/env python3
"""D.2: scarica un sito WordPress (default darktable.info/en) in Markdown pulito per LLM.

Per ogni URL della sitemap: estrae solo il contenuto dell'<article>, converte in Markdown
(front matter con url/titolo/lastmod), scarica le immagini in locale e riscrive i link.
Riprendibile (salta le pagine già scaricate), con pausa tra le richieste e robots.txt rispettato.
Output in processed/<nome>/ (gitignored): <percorso>.md, images/, _index.md.
Licenza del sito (termini, art. 2A): testi e foto originali CC BY-SA 4.0, screenshot GPLv3, contenuti degli
utenti (forum/commenti) esclusi. Ogni file riporta autore, licenza e testo di attribuzione nel front matter.

    python d2_download_site.py                 # scarica tutto
    python d2_download_site.py --no-images     # solo testo
    python d2_download_site.py --limit 5       # prova
"""
from __future__ import annotations

import argparse
import hashlib
import re
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse
from urllib.robotparser import RobotFileParser

import html2text
import requests
from bs4 import BeautifulSoup

UA = "darktable-docs-research/1.0 (personal study; polite crawler)"
SKIP = re.compile(r"privacy-policy|terms-of-service")


def fetch(sess, url, tries=3):
    for i in range(tries):
        try:
            r = sess.get(url, timeout=30)
            if r.status_code == 200:
                return r
            if r.status_code in (404, 410):
                return None
        except requests.RequestException:
            pass
        time.sleep(2 * (i + 1))
    return None


def best_src(img, base):
    srcset = img.get("data-srcset") or img.get("srcset")
    if srcset:  # prende la variante più larga
        cands = []
        for part in srcset.split(","):
            bits = part.strip().split()
            if bits:
                w = int(bits[1][:-1]) if len(bits) > 1 and bits[1].endswith("w") and bits[1][:-1].isdigit() else 0
                cands.append((w, bits[0]))
        if cands:
            return urljoin(base, max(cands)[1])
    src = img.get("data-src") or img.get("data-lazy-src") or img.get("src")
    return urljoin(base, src) if src and not src.startswith("data:") else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", default="https://darktable.info")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--out", default="processed/darktable-info-en")
    ap.add_argument("--delay", type=float, default=1.0)
    ap.add_argument("--no-images", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    out = Path(a.out)
    (out / "images").mkdir(parents=True, exist_ok=True)
    sess = requests.Session()
    sess.headers["User-Agent"] = UA
    rp = RobotFileParser(f"{a.base}/robots.txt")
    rp.read()

    sm = fetch(sess, f"{a.base}/{a.lang}/sitemap.xml")
    entries = re.findall(r"<url>\s*<loc>([^<]+)</loc>(?:\s*<lastmod>([^<]*)</lastmod>)?", sm.text)
    entries = [(u, lm) for u, lm in entries if not SKIP.search(u) and rp.can_fetch(UA, u)]
    if a.limit:
        entries = entries[:a.limit]
    print(f"{len(entries)} pagine")

    # Contenuto reale via REST API di WordPress: l'HTML statico di molte pagine ha l'<article> vuoto.
    api = {}
    for kind in ("pages", "posts"):
        pg = 1
        while True:
            r = sess.get(f"{a.base}/wp-json/wp/v2/{kind}", params={"per_page": 100, "page": pg,
                         "_fields": "link,title,content"}, timeout=60)
            if r.status_code != 200 or not r.json():
                break
            for it in r.json():
                api[it["link"].rstrip("/")] = it["content"]["rendered"]
            pg += 1
            time.sleep(a.delay)
    print(f"{len(api)} contenuti dall'API")

    index, imgmap = [], {}

    for n, (url, lastmod) in enumerate(entries, 1):
        rel = urlparse(url).path.strip("/")
        rel = re.sub(rf"^{a.lang}/", "", rel) or "index"
        dest = out / f"{rel}.md"
        if dest.exists() and not a.force:
            index.append((rel, url, dest.read_text().split("\n", 3)[1][7:-1]))
            continue
        time.sleep(a.delay)
        r = fetch(sess, url)
        if r is None:
            print(f"[{n}] ERRORE {url}")
            continue
        soup = BeautifulSoup(r.text, "html.parser")
        art = soup.select_one("article") or soup.select_one("main")
        if url.rstrip("/") in api and api[url.rstrip("/")].strip():
            art = BeautifulSoup("<div>" + api[url.rstrip("/")] + "</div>", "html.parser")
        if art is None:
            print(f"[{n}] nessun contenuto {url}")
            continue
        for t in art.select("script,style,noscript,nav,form,button,.sharedaddy,.post-share,.owp-share,#comments,.comments-area,#respond,.comment-respond,.post-meta,.entry-meta"):
            t.decompose()
        title = (soup.select_one("h1") or soup.title).get_text(" ", strip=True)
        for fr in art.find_all("iframe"):
            src = fr.get("src") or fr.get("data-src") or ""
            if src:
                p = soup.new_tag("p")
                p.string = f"[Video incorporato]({src})"
                fr.replace_with(p)
        depth = rel.count("/")
        for im in art.find_all("img"):
            src = best_src(im, url)
            if not src:
                im.decompose()
                continue
            if not a.no_images:
                if src not in imgmap:
                    name = hashlib.md5(src.encode()).hexdigest()[:8] + "-" + Path(urlparse(src).path).name
                    f = out / "images" / name
                    if not f.exists():
                        time.sleep(a.delay / 2)
                        ir = fetch(sess, src)
                        if ir is not None:
                            f.write_bytes(ir.content)
                    imgmap[src] = name if f.exists() else None
                if imgmap[src]:
                    im["src"] = "../" * depth + "images/" + imgmap[src]
                else:
                    im["src"] = src
            else:
                im["src"] = src
            for k in ("srcset", "data-src", "data-srcset", "sizes", "loading"):
                im.attrs.pop(k, None)
        h = html2text.HTML2Text()  # istanza nuova: lo stato interno si "incastra" tra pagine
        h.body_width = 0
        h.unicode_snob = True
        body = h.handle(str(art))
        body = re.sub(r"\n{3,}", "\n\n", body).strip()
        if body and not body.startswith("# "):
            body = f"# {title}\n\n{body}"
        dest.parent.mkdir(parents=True, exist_ok=True)
        safe = title.replace('"', "'")
        fm = (f'---\ntitle: "{safe}"\nurl: {url}\nlastmod: {lastmod or ""}\n'
              f'author: darktable.info\nlicense: CC BY-SA 4.0 (testi e fotografie originali; screenshot del software GPLv3)\n'
              f'license_url: https://creativecommons.org/licenses/by-sa/4.0/\n'
              f'attribution: "{safe}" di darktable.info, {url}, CC BY-SA 4.0. Citare e indicare le modifiche; adattamenti con la stessa licenza.\n---\n\n')
        dest.write_text(fm + body + "\n")
        index.append((rel, url, f'"{safe}"'))
        print(f"[{n}/{len(entries)}] {rel}  ({len(body)} car.)")

    lines = ["# Indice darktable.info\n"] + [f"- [{t.strip(chr(34))}]({rel}.md) — {u}" for rel, u, t in sorted(index)]
    (out / "_index.md").write_text("\n".join(lines) + "\n")
    print(f"Fatto: {len(index)} pagine in {out}")


if __name__ == "__main__":
    main()
