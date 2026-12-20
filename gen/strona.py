"""Składa index.html: podmienia rozdziały w wersji podręcznikowej, resztę zostawia.
Źródło bazowe: /tmp/index-orig.html (pierwotna strona z gita) → index.html."""
import re, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from tresc import ROZDZIALY, CSS
import tresc9

def iframes(html, sid):
    sec = re.search(rf'<section id="{sid}">.*?</section>', html, re.S).group(0)
    m = re.search(r'<ul>.*?</ul>', sec, re.S)
    return m.group(0) if m else ""

def sekcja(sid, r, stare):
    h = [f'<section id="{sid}"><h2>{r["tytul"]}</h2>']
    h.append(f'<h3>1. Problem</h3><p>{r["problem"]}</p>')
    h.append(f'<h3>2. Teoria w pigułce</h3>{r["teoria"]}<div class="zap"><b>Zapamiętaj</b>{r["zapamietaj"]}</div>')
    h.append(f'<h3>3. Przykład krok po kroku</h3><p class="intro">{r["przyklad"]}</p>')
    for i, (plik, podpis) in enumerate(r["kroki"]):
        kl = "krok calosc" if "calosc" in plik else "krok"
        h.append(f'<figure class="{kl}"><figcaption>{podpis}</figcaption><img src="rys/{plik}" alt="{sid} krok {i}"></figure>')
    if r.get("wynik"): h.append(f'<div class="wyn"><b>Odpowiedź:</b> {r["wynik"]}</div>')
    h.append('<h3>4. Typowe błędy</h3><ul class="bl">' + "".join(f"<li>{b}</li>" for b in r["bledy"]) + '</ul>')
    h.append(f'<h3>5. Zadanie do samodzielnego rozwiązania</h3>{r["zadanie"]}')
    ifr = r.get("wideo") or iframes(stare, sid)
    if ifr: h.append(f'<h3>6. Wideo</h3>{ifr}')
    h.append('<p class="top"><a href="#spis">↑ spis treści</a></p></section>')
    return "".join(h)

def main():
    stare = open("/tmp/index-orig.html").read()
    html = stare
    for sid, r in ROZDZIALY.items():
        nowa = sekcja(sid, r, stare)
        html = re.sub(rf'<section id="{sid}">.*?</section>', lambda m: nowa, html, count=1, flags=re.S)
    html = html.replace("</section></main>", "</section>" + tresc9.sekcja() + "</main>", 1)
    html = html.replace('</a></li></ol></nav>', f'</a></li><li><a href="#r9">{tresc9.TYTUL[3:]}</a></li></ol></nav>', 1)
    html = re.sub(r'<style>.*?</style>', lambda m: "<style>" + CSS + tresc9.CSS + "</style>", html, count=1, flags=re.S)
    html = html.replace("<p>Tematy, zadania, rysunki, wykład i YouTube w jednym miejscu</p>",
                        "<p>Podręcznik przed kolokwium: problem → teoria → przykład krok po kroku → błędy → zadanie → wideo</p>")
    menu = open(os.path.join(ROOT, "gen", "menu.html")).read()
    if "id=\"hb\"" not in html:
        html = html.replace("</body>", menu + "</body>")
    open(os.path.join(ROOT, "index.html"), "w").write(html)
    print("index.html:", len(html), "B")

if __name__ == "__main__":
    main()
