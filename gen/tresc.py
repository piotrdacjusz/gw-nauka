"""Treść rozdziałów podręcznika (HTML)."""
CSS = """body{margin:0;font:17px/1.6 -apple-system,system-ui,sans-serif;background:#f4f3ef;color:#1b1b1b}
header{background:#1f4e3d;color:#fff;padding:16px}header h1{margin:0;font-size:22px}header p{margin:4px 0 0;opacity:.85;font-size:14px}
main{max-width:760px;margin:0 auto;padding:8px 10px 60px}
a{color:#1f4e3d}nav ol{padding-left:22px}nav li{margin:4px 0}
section{background:#fff;border-radius:12px;padding:12px 12px 8px;margin:16px 0;box-shadow:0 1px 3px #0002}
h2{font-size:21px;margin:4px 0 8px;color:#1f4e3d}h3{font-size:17px;margin:18px 0 6px;border-bottom:2px solid #1f4e3d22;padding-bottom:2px}
img{width:100%;height:auto;background:#fff;display:block}
.zap{background:#eef5f0;border-left:5px solid #1f4e3d;padding:8px 12px;border-radius:6px;margin:10px 0}.zap ol,.zap ul{margin:4px 0;padding-left:20px}
.krok{margin:14px -6px 18px;padding:0}.krok figcaption{font-size:16px;margin:0 6px 6px;padding:6px 10px;background:#f7f7f4;border-radius:6px}
.krok figcaption b{color:#1f4e3d}.krok img{border:1px solid #ddd;border-radius:6px}
.calosc figcaption b{color:#c0392b}
.wyn{background:#fbeeec;border-left:5px solid #c0392b;padding:8px 12px;border-radius:6px;margin:10px 0}
.bl li{margin:6px 0}.top{font-size:15px;margin:14px 0 4px}
.zad{border:1px dashed #1f4e3d;border-radius:8px;padding:8px 10px;margin:8px 0}.zad img{border:1px solid #ddd;margin-top:6px}
details{margin:8px 0}summary{color:#1f4e3d;font-weight:600}
.leg{font-size:14px;color:#555}.leg i{font-style:normal;padding:0 4px;border-radius:3px}"""

def wideo(drive=None, yt=None, tyt_d="", tyt_y=""):
    h = ["<ul>"]
    if drive:
        h.append(f'<li style="list-style:none;margin:10px 0">🎬 {tyt_d}<div style="position:relative;padding-top:56.25%;margin-top:6px"><iframe src="https://drive.google.com/file/d/{drive}/preview" allow="autoplay; fullscreen" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:8px"></iframe></div></li>')
    if yt:
        h.append(f'<li style="list-style:none;margin:10px 0">▶️ {tyt_y}<div style="position:relative;padding-top:56.25%;margin-top:6px"><iframe src="https://www.youtube-nocookie.com/embed/{yt}" allow="fullscreen" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:8px"></iframe></div></li>')
    h.append("</ul>")
    return "".join(h)

LEG = '<p class="leg">Legenda rysunków: <b>czarne</b> = dane, <b style="color:#1f4e3d">zielone</b> = to, co robimy w tym kroku, <b style="color:#999">szare</b> = kroki wcześniejsze, <b style="color:#c0392b">czerwone</b> = wynik. Ciągła = widoczna, przerywana = niewidoczna, cienka pionowa = odnosząca.</p>'

ROZDZIALY = {
"r3": dict(
 tytul="3. Przebicie prostej z płaską figurą",
 problem="Dane są rzuty prostej <i>l</i> i wielokąta (trójkąta, czworokąta ABCD). Trzeba wyznaczyć punkt przebicia <b>P</b>, czyli punkt wspólny prostej i figury, albo wykazać, że go nie ma. Na koniec zaznaczasz widoczność prostej.",
 teoria="<p>Na rysunku l″ i l′ przecinają boki figury, ale to pozór: w przestrzeni prosta i bok zwykle się mijają. Uczciwe przecięcie dostaniesz dopiero w jednej płaszczyźnie. Dlatego przez <i>l</i> prowadzisz <b>płaszczyznę pionowo rzutującą α</b> (prostopadłą do π₂). Na π₂ jest ona kreską, która pokrywa się z l″, więc piszesz α″ = l″. Płaszczyzna α tnie figurę wzdłuż prostej <i>m</i>; <i>m</i> i <i>l</i> leżą w α, więc mają punkt wspólny: to szukany P.</p>",
 zapamietaj="<ol><li>α″ = l″</li><li>α″ ∩ boki → 1″, 2″</li><li>odnoszące w dół na te same boki → 1′, 2′; m′ = 1′2′</li><li>P′ = m′ ∩ l′, odnoszącą w górę → P″ na l″</li><li>P′ poza figurą ⇒ <b>brak przebicia — napisz to na arkuszu</b></li></ol>",
 przyklad="Zadanie 1 z kolokwium (W1, zad. 1), współrzędne odczytane z arkusza i policzone. " + LEG,
 kroki=[
  ("r3-k0.svg", "<b>Dane.</b> Prosta l i czworokąt ABCD w dwóch rzutach. Nic jeszcze nie konstruujemy."),
  ("r3-k1.svg", "<b>Krok 1.</b> Przez prostą l prowadzimy płaszczyznę pionowo rzutującą α. Na π₂ widać ją jako kreskę pokrywającą się z l″, więc tylko ją opisujemy: α″ = l″."),
  ("r3-k2.svg", "<b>Krok 2.</b> Kreska α″ przecina boki A″D″ i D″C″. Te punkty nazywamy 1″ i 2″: w nich płaszczyzna α tnie brzeg czworokąta."),
  ("r3-k3.svg", "<b>Krok 3.</b> Odnosimy 1″ i 2″ pionowo w dół na <i>te same boki</i>: 1′ na A′D′, 2′ na D′C′. Prosta m′ = 1′2′ to krawędź przecięcia α z płaszczyzną czworokąta. m i l leżą w α, więc naprawdę się przecinają."),
  ("r3-k4.svg", "<b>Krok 4.</b> Przedłużamy m′ do przecięcia z l′: to P′, odnoszącą w górę dostajemy P″ na l″. P′ wypada <b>poza</b> czworokątem A′B′C′D′ (na przedłużeniu m′ za bokiem A′D′). Prosta przebija płaszczyznę figury, ale nie samą figurę."),
  ("r3-k5.svg", "<b>Krok 5. Widoczność na π₂.</b> Punkty konkurencyjne: 1 (na boku AD) i 3 (na prostej l) mają wspólny bis 1″ ≡ 3″. Odnosimy 3 w dół na l′. 1′ leży niżej na arkuszu niż 3′, czyli dalej od osi, bliżej nas. Z przodu widać więc bok AD, a prosta jest za figurą: l″ między 1″ a 2″ rysujemy przerywaną."),
  ("r3-k6.svg", "<b>Krok 6. Widoczność na π₁.</b> l′ przecina bok B′C′: punkty konkurencyjne 4 (na boku BC) i 5 (na l), 4′ ≡ 5′. Odnosimy w górę: 5″ jest wyżej niż 4″, więc z góry widać prostą. l′ rysujemy ciągłą na całej długości."),
  ("r3-calosc.svg", "<b>Całość.</b> Gotowy arkusz: konstrukcja α, 1, 2, m, P poza figurą i widoczność l na obu rzutach."),
 ],
 wynik="prosta l <b>nie przebija</b> wielokąta ABCD (P leży poza figurą). Na π₂ odcinek l″ między 1″ a 2″ przerywany, na π₁ l′ ciągła. Sprawdzone drugą drogą (płaszczyzna poziomo rzutująca przez l′): ten sam wniosek.",
 bledy=["Branie przecięcia l′ z bokiem na rysunku za punkt przebicia, bez płaszczyzny pomocniczej. To tylko pozór, w przestrzeni te proste się mijają.",
        "Odnoszenie 1″ i 2″ na niewłaściwy bok albo „na oko”. Odnosząca jest dokładnie prostopadła do x₁₂, a punkt ląduje na tym samym boku na drugim rzucie.",
        "Puste pole, gdy P′ wypadł poza figurą. Trzeba napisać „brak punktu przebicia” — prowadząca mówiła, że to konieczne."],
 zadanie='<div class="zad">Rozwiąż W1 zad. 1 drugi raz, ale <b>płaszczyzną poziomo rzutującą β′ = l′</b>: punkty na bokach A′D′ i B′C′ odnieś w górę, połącz w n″ i przetnij z l″. Musi wyjść to samo: P poza figurą.<a href="zad/w1-1.png"><img src="zad/w1-1.png" alt="arkusz W1 zad. 1"></a></div>',
),
"r6": dict(
 tytul="6. Widoczność",
 problem="Prosta <i>l</i> przebija trójkąt ABC w punkcie P (wyznaczonym metodą z rozdziału 3). Trzeba ustalić, które części prostej są widoczne, a które zasłania trójkąt — osobno na π₂ i na π₁. Za złą widoczność traci się ok. pół punktu, za brak — do punktu.",
 teoria="<p>Gdy dwa elementy nachodzą na siebie na jednym rzucie, rozstrzygasz to <b>punktami konkurencyjnymi</b>: to dwa punkty (jeden na boku, drugi na prostej), które na tym rzucie się pokrywają, a różnią się na drugim. Patrzysz na drugi rzut:</p><ul><li><b>π₂ (z przodu):</b> widać ten punkt, którego prim jest <b>dalej od osi</b> (bliżej nas).</li><li><b>π₁ (z góry):</b> widać ten punkt, którego bis jest <b>wyżej</b>.</li></ul><p>Widoczność prostej zmienia się tylko w punkcie przebicia P i na brzegu figury, więc jedno sprawdzenie na każdym rzucie wystarczy.</p>",
 zapamietaj="<b>Wyżej widać z góry, bliżej widać z przodu.</b> Wysokość czytasz z bisa, głębokość z prima — zawsze z <i>drugiego</i> rzutu.",
 przyklad="Prosta l i trójkąt ABC, punkt przebicia P już wyznaczony. " + LEG,
 kroki=[
  ("r6-k0.svg", "<b>Dane.</b> Trójkąt ABC, prosta l i punkt przebicia P (z rozdziału 3). Na razie l jest narysowana ciągłą — jeszcze nie wiemy, co jest zasłonięte."),
  ("r6-k1.svg", "<b>Krok 1. Punkty konkurencyjne na π₂.</b> Tam, gdzie l″ przecina bok A″B″, leżą dwa punkty: 1 na boku AB i 2 na prostej l; z przodu się pokrywają (1″ ≡ 2″). Odnosimy w dół: 2′ jest niżej niż 1′, czyli prosta jest bliżej nas niż bok."),
  ("r6-k2.svg", "<b>Krok 2. Wniosek na π₂.</b> Od boku A″B″ do P″ prosta jest przed trójkątem — ciągła. W P przechodzi przez trójkąt na drugą stronę, więc od P″ do boku A″C″ jest za nim — przerywana. Poza obrysem trójkąta l″ jest ciągła."),
  ("r6-k3.svg", "<b>Krok 3. Punkty konkurencyjne na π₁.</b> Tam, gdzie l′ przecina bok B′C′, leżą punkty 3 (na boku BC) i 4 (na l), 3′ ≡ 4′. Odnosimy w górę: 3″ jest wyżej niż 4″, więc z góry widać bok — prosta jest tam pod trójkątem."),
  ("r6-k4.svg", "<b>Krok 4. Wniosek na π₁.</b> Od P′ do boku B′C′ prosta jest pod trójkątem — przerywana. Po drugiej stronie P zmienia stronę, więc od P′ w stronę A′ jest nad trójkątem — ciągła."),
  ("r6-calosc.svg", "<b>Całość.</b> Prosta z widocznością na obu rzutach. Zauważ: na każdym rzucie przerywany jest inny kawałek."),
 ],
 wynik="π₂: l″ przerywana od P″ do boku A″C″; π₁: l′ przerywana od P′ do boku B′C′. Zgodność z liczeniem zasłaniania sprawdzona w kontrola-r6.txt.",
 bledy=["Rozstrzyganie widoczności na oko, bez drugiego rzutu. Na tym samym rzucie nie da się tego odczytać.",
        "Pomylenie kryterium: na π₁ porównujesz wysokość (z bisa), na π₂ głębokość (z prima) — nie odwrotnie.",
        "Zapomnienie, że w punkcie przebicia P widoczność się zmienia: prosta „przechodzi na drugą stronę” figury."],
 zadanie='<div class="zad"><b>W2 zad. 1</b> (kolokwium, termin 2): wyznacz punkty przebicia prostą l ostrosłupa ABCDW i zaznacz widoczność. Przebicie robisz jak w rozdziale 4, a widoczność odcinka poza PQ — punktami konkurencyjnymi jak wyżej. Odcinek PQ jest w środku bryły: przerywany.<a href="zad/t2-1.png"><img src="zad/t2-1.png" alt="arkusz W2 zad. 1"></a></div>',
),
"r7": dict(
 tytul="7. Przenikanie z graniastosłupem stojącym na π₁",
 problem="Ostrosłup KLMW przenika graniastosłup prosty o podstawie ABCD stojący na rzutni poziomej π₁. Trzeba wyznaczyć <b>linię przenikania</b> — łamaną, wzdłuż której ściany jednej bryły wchodzą w drugą — i zaznaczyć widoczność. Ten typ zadania dostanie każdy.",
 teoria="<p>Ściany boczne graniastosłupa stojącego na π₁ są pionowe, więc z góry są <b>kreskami</b> — bokami podstawy A′B′C′D′. Punkt, w którym krawędź ostrosłupa wchodzi w ścianę, widzisz od razu na π₁: to przecięcie krawędzi z bokiem podstawy. Odnosisz go w górę na tę samą krawędź na π₂ i sprawdzasz, czy wypadł między podstawami (0 &lt; z &lt; H). Żadnych płaszczyzn pomocniczych.</p><p><b>Wyjątek:</b> pionowa krawędź graniastosłupa jest z góry punktem. Jeśli ten punkt leży w rzucie ostrosłupa, krawędź przebija jego ścianę — wtedy prowadzisz w tej ścianie prostą pomocniczą przez wierzchołek i ten punkt (jak 21.11).</p>",
 zapamietaj="<ol><li>Na π₁: krawędzie ostrosłupa × boki podstawy → punkty 1′, 2′, …</li><li>Odnoszące w górę na te same krawędzie → 1″, 2″, …; kontrola 0 &lt; z &lt; H</li><li>Sprawdź krawędzie pionowe A, B, C, D (wyjątek)</li><li>Łącz dwa punkty <b>tylko</b>, gdy leżą na tej samej ścianie graniastosłupa <b>i</b> tej samej ścianie ostrosłupa</li><li>Widoczność: ściana z tyłu ⇒ jej odcinki przerywane</li></ol>",
 przyklad="Przykład analogiczny do W1 zad. 2 z kolokwium (inne liczby, ten sam układ). " + LEG,
 kroki=[
  ("r7-k0.svg", "<b>Dane.</b> Ostrosłup KLMW (podstawa KLM, wierzchołek W) i graniastosłup o podstawie ABCD i wysokości H stojący na π₁. Na π₂ graniastosłup to prostokąt z pionowymi krawędziami nad A″, B″, C″, D″."),
  ("r7-k1.svg", "<b>Krok 1.</b> Na π₁ ściana AD jest kreską A′D′. Krawędzie boczne K′W′, L′W′, M′W′ przecinają ją w punktach 1′, 2′, 3′ — tu wchodzą w graniastosłup."),
  ("r7-k2.svg", "<b>Krok 2.</b> Odnosimy 1′, 2′, 3′ w górę na K″W″, L″W″, M″W″ i dostajemy 1″, 2″, 3″. Kontrola: wszystkie leżą między dolną a górną podstawą (0 &lt; z &lt; H), więc są prawdziwe."),
  ("r7-k3.svg", "<b>Krok 3.</b> To samo dla ściany wyjścia C′D′: punkty 4′, 5′, 6′ na prim, odnoszące w górę → 4″, 5″, 6″. Krawędzie pionowe: żaden z punktów A′, B′, C′, D′ nie leży w rzucie ostrosłupa, więc dodatkowych punktów nie ma."),
  ("r7-k4.svg", "<b>Krok 4.</b> Łączymy punkty leżące na tej samej ścianie obu brył: 1–2 (ściana AD i ściana KLW), 2–3 (AD i LMW), 3–1 (AD i MKW); tak samo 4–5–6 na ścianie CD. Wychodzą dwa trójkąty: ostrosłup przechodzi przez graniastosłup na wylot. Na π₁ te linie leżą na bokach A′D′ i C′D′."),
  ("r7-k5.svg", "<b>Krok 5. Widoczność.</b> D′ jest najbliżej osi, czyli najdalej od nas, więc ściany AD i CD są tylnymi ścianami graniastosłupa: na π₂ oba trójkąty i krawędź nad D″ są przerywane. Fragmentów krawędzi ostrosłupa w środku graniastosłupa nie rysujemy, a te za nim są przerywane. Na π₁ krawędź podstawy L′M′ leży pod ostrosłupem — przerywana."),
  ("r7-calosc.svg", "<b>Całość.</b> Linia przenikania (czerwona) z widocznością: trójkąt 1-2-3 na ścianie AD, trójkąt 4-5-6 na ścianie CD."),
 ],
 wynik="dwa zamknięte trójkąty przenikania: 1-2-3 na ścianie AD i 4-5-6 na ścianie CD; na π₂ oba przerywane (tylne ściany), na π₁ pokrywają się z A′D′ i C′D′.",
 bledy=["Łączenie punktów „na skróty”, np. 3 z 4. Odcinek przenikania biegnie po ścianie, więc jego końce muszą leżeć na tej samej ścianie <i>obu</i> brył.",
        "Brak kontroli wysokości: punkt odniesiony powyżej górnej podstawy albo poniżej π₁ nie istnieje — krawędź mija graniastosłup.",
        "Pominięcie krawędzi pionowych graniastosłupa, gdy wierzchołek podstawy leży w rzucie ostrosłupa.",
        "Wszystko ciągłe na π₂. Odcinki na tylnych ścianach są przerywane."],
 zadanie='<div class="zad"><b>W1 zad. 2</b> (kolokwium): wyznacz linię przenikania ostrosłupa KLMW z graniastosłupem prostym stojącym na π₁ (podstawa ABCD) i zaznacz widoczność. <a href="https://drive.google.com/file/d/1d4vb4hWS2x_Fy3Nrfr35-5KXwVggMavm/view">PDF z etapami rozwiązania</a>.<a href="zad/w1-2.png"><img src="zad/w1-2.png" alt="arkusz W1 zad. 2"></a><details><summary>Wskazówka (odsłoń po próbie)</summary>Krawędzie KW, LW, MW wchodzą przez bok A′D′ (punkty 1, 2, 3) i wychodzą przez C′D′ (4, 5, 6). Wierzchołki A′–D′ leżą poza rzutem ostrosłupa, więc wychodzą dwa trójkąty 1-2-3 i 4-5-6. Na π₂ oba przerywane (AD i CD to tylne ściany), krawędź nad D″ też przerywana.</details></div>',
 wideo=wideo("14IQpaZ46v0Hpt-XW8DD1LbEe7SY1cpHw", "ZTMwJ1BaQ0w", "Wykład 22.11: przenikanie graniastosłupa z ostrosłupem (przycięte)", "YouTube: Rzuty Monge'a — przenikanie wielościanów"),
),
}
