#!/usr/bin/env python3
"""Projde všechny stránky webu a ověří, že každý odkaz, skript, styl a obrázek vrací 200.

    python3 tools/odkazy.py [základní URL]      # výchozí http://127.0.0.1:4176/
Vnitřní odkazy prochází celé (včetně kotev), vnější (onchat.cz) jen čte metodou GET.
"""
import re, sys, urllib.request, urllib.parse

base = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:4176/").rstrip("/") + "/"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) link-check"}
cache = {}


def get(u):
    u = u.split("#")[0]
    if u not in cache:
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r:
                cache[u] = (r.status, r.read().decode("utf-8", "replace") if "html" in r.headers.get("Content-Type", "") else "")
        except Exception as e:  # noqa: BLE001
            cache[u] = (getattr(e, "code", str(e)), "")
    return cache[u]


todo, seen, bad, ext, edges = [base], set(), [], set(), 0
while todo:
    page = todo.pop()
    if page in seen:
        continue
    seen.add(page)
    status, body = get(page)
    if status != 200:
        bad.append(f"{status} {page}")
        continue
    if 'name="robots" content="noindex, nofollow"' not in body:
        bad.append(f"chybí noindex: {page}")
    for attr, ref in re.findall(r'\b(href|src)="([^"]+)"', body):
        if ref.startswith(("mailto:", "data:", "#")):
            if ref.startswith("#") and len(ref) > 1 and f'id="{ref[1:]}"' not in body:
                bad.append(f"kotva {ref} chybí na {page}")
            continue
        u = urllib.parse.urljoin(page, ref)
        edges += 1
        if u.startswith(base):
            s, b = get(u)
            if s != 200:
                bad.append(f"{s} {u} (z {page})")
            elif "#" in u and f'id="{u.split("#")[1]}"' not in b:
                bad.append(f"kotva {u} chybí (z {page})")
            if attr == "href" and b and u.split("#")[0] not in seen:
                todo.append(u.split("#")[0])
        else:
            ext.add(u)
for u in sorted(ext):
    s, _ = get(u)
    if s != 200:
        bad.append(f"{s} {u} (vnější)")
print(f"Stránek: {len(seen)}, zkontrolovaných odkazů a souborů: {edges}, vnějších adres: {len(ext)}")
print("\n".join(sorted(seen)))
print("CHYBY:\n" + "\n".join(bad) if bad else "Všechny odkazy vrací 200, všechny stránky mají noindex.")
sys.exit(1 if bad else 0)
