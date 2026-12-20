"""Rozdział 9: kolokwium 20.12, wariant 2 — treść. Liczby z kontrola-r9.txt."""

TYTUL = "9. Kolokwium 20.12 — wariant 2"

CSS = """
h4{font-size:16px;margin:16px 0 6px;color:#1f4e3d}#r9 h3{margin-top:26px}
.spr{background:#fff8e6;border-left:5px solid #d9a400;padding:8px 12px;border-radius:6px;margin:8px 0;font-size:16px}"""

ZADANIA = {}

ZADANIA[3] = dict(
 tytul="Zadanie 3. Długość odcinka AB",
 arkusz="zad/k20-z3.png",
 sprawdz="Z3: |AB| ≈ 64 mm, odczytane na π₁ z A₁′B′, a A₁″B″ ∥ x₁₂",
 kroki=[
  ("r9-z3-k0.svg", "<b>Dane.</b> Odcinek AB z arkusza. A″B″ ma 60,4 mm, A′B′ ma 61,1 mm i żadna z tych liczb nie jest długością AB, bo odcinek nie jest równoległy do żadnej rzutni."),
  ("r9-z3-k1.svg", "<b>Krok 1.</b> Oś obrotu l prostopadła do π₂ przez B, jak na zajęciach 6.12. Na π₂ oś to punkt: l″ ≡ B″. Na π₁ kreska prostopadła do x₁₂. B leży na osi, więc stoi."),
  ("r9-z3-k2.svg", "<b>Krok 2.</b> Na π₂ kręcisz A″ cyrklem wokół B″, aż A₁″B″ będzie równoległe do x₁₂. Wystarczy łuk. Kąta nie mierzysz, tylko go oznaczasz: ω."),
  ("r9-z3-k3.svg", "<b>Krok 3.</b> A obraca się w płaszczyźnie ε równoległej do π₂, więc jego głębokość się nie zmienia. A₁′ leży na prostej przez A′ równoległej do x₁₂ (ślad ε′), na odnoszącej z A₁″."),
  ("r9-z3-k4.svg", "<b>Krok 4.</b> A₁B jest teraz równoległy do π₁, więc A₁′B′ to prawdziwa długość."),
  ("r9-z3-calosc.svg", "<b>Rozwiązanie.</b> Wynik to gruba kreska A₁′B′. Cienka przerywana pod nią to dane A′B′: kąt obrotu jest mały, więc obie prawie się pokrywają."),
  ("r9-z3-r1.svg", "<b>Drugi sposób: trójkąt różnicowy, krok 1.</b> Przy małym kącie obrotu czytelniejszy. Na π₁ odczytujesz Δy, różnicę odległości A′ i B′ od osi (21,2 mm)."),
  ("r9-z3-r2.svg", "<b>Krok 2.</b> Na π₂ w B″ stawiasz prostopadłą do A″B″ i odkładasz na niej Δy: punkt B₀."),
  ("r9-z3-r3.svg", "<b>Krok 3.</b> A″B₀ to prawdziwa długość. Musi wyjść to samo co z obrotu."),
  ("r9-z3-roznicowy.svg", "<b>Trójkąt różnicowy — rozwiązanie.</b>"),
 ],
 wynik="|AB| ≈ 64,0 mm (arkusz wydrukowany 1:1). Kontrola trójkątem różnicowym: √(60,4² + 21,2²) = 64,0, gdzie 21,2 mm to różnica głębokości A i B.",
 analog=dict(
  tresc="A(0; 14; 22), B(48; 40; 52) w mm: pierwsza liczba wzdłuż osi, druga to odległość od π₂ (prim pod osią), trzecia wysokość (bis nad osią). Wyznacz długość AB obrotem wokół osi prostopadłej do π₂ przez B.",
  rys="r9-z3a-calosc.svg",
  odp="|AB| ≈ 62,3 mm. A″B″ = 56,6 mm, różnica głębokości 26 mm, √(56,6² + 26²) = 62,3.",
 ),
 metoda="<p>Oś prostopadła do π₂ zmienia tylko bis: punkt kręci się na π₂, a na π₁ jedzie po prostej równoległej do osi x₁₂. Oś pionowa (rozdział 8) działa na odwrót. Obie dają tę samą liczbę. Bierz tę, przy której łuk mieści się na kartce.</p>",
 bledy=["A₁′ postawiony na głębokości B′ zamiast A′. Obracany punkt zachowuje własną odległość od π₂.",
        "Długość zmierzona na π₂. A₁″B″ leży poziomo, ale to wciąż rzut; prawdziwa długość jest na π₁.",
        "Brak opisów l″ ≡ B″, ω, A₁″, A₁′. Za opisy są punkty."],
)

ZADANIA[4] = dict(
 tytul="Zadanie 4. Wielkość trójkąta ABC",
 arkusz="zad/k20-z4.png",
 sprawdz="Z4: jeden obrót wokół pionowej osi, trójkąt A″B₁″C₁″ na π₂ o bokach ≈ 34, 38 i 57 mm",
 kroki=[
  ("r9-z4-k0.svg", "<b>Dane.</b> Trójkąt ABC. Na π₁ punkty A′, B′, C′ leżą na jednej prostej."),
  ("r9-z4-k1.svg", "<b>Krok 1.</b> Prim trójkąta jest kreską, więc płaszczyzna α trójkąta jest prostopadła do π₁: α′ = A′C′. Na zajęciach 6.12 pierwszy obrót robił właśnie to. Tu dostajesz go w prezencie i zostaje jeden obrót."),
  ("r9-z4-k2.svg", "<b>Krok 2.</b> Oś obrotu l pionowa przez A: l′ ≡ A′, l″ to pionowa kreska przez A″. A stoi w miejscu."),
  ("r9-z4-k3.svg", "<b>Krok 3.</b> Na π₁ obracasz α′ wokół A′, aż stanie równolegle do x₁₂. C′ jedzie po łuku do C₁′, B′ po swoim łuku do B₁′. Kąt jest ten sam, więc B₁′ ląduje na A′C₁′ w odległości |A′B′| od A′."),
  ("r9-z4-k4.svg", "<b>Krok 4.</b> Oś jest pionowa, więc wysokości się nie zmieniają. B₁″ i C₁″ leżą na poziomych przez B″ i C″, na odnoszących z B₁′ i C₁′."),
  ("r9-z4-k5.svg", "<b>Krok 5.</b> Płaszczyzna trójkąta jest teraz równoległa do π₂. A″B₁″C₁″ to trójkąt w prawdziwej wielkości."),
  ("r9-z4-calosc.svg", "<b>Rozwiązanie.</b>"),
 ],
 wynik="trójkąt A″B₁″C₁″; boki AB ≈ 34,4 mm, BC ≈ 38,2 mm, CA ≈ 56,6 mm, pole ≈ 641 mm² (arkusz 1:1). Boki policzone z przestrzeni i zmierzone na A″B₁″C₁″ zgadzają się co do 0,05 mm.",
 analog=dict(
  tresc="A(0; 10; 18), B(30; 28; 48), C(50; 40; 30) w mm, układ jak wyżej. Sprawdź najpierw, czy A′, B′, C′ leżą na jednej prostej, potem wyznacz rzeczywistą wielkość trójkąta.",
  rys="r9-z4a-calosc.svg",
  odp="Tak, prim jest kreską. Po obrocie wokół pionowej osi przez A: AB ≈ 46,1 mm, BC ≈ 29,5 mm, CA ≈ 59,5 mm, pole ≈ 665 mm².",
 ),
 metoda="<p>Zanim cokolwiek obrócisz, popatrz, czy któryś rzut trójkąta nie jest kreską. Kreska na π₁ to płaszczyzna prostopadła do π₁, kreska na π₂ to płaszczyzna prostopadła do π₂. Wtedy wystarczy jeden obrót. To samo da kład na π₁: z A′, B′, C′ odkładasz prostopadle do α′ wysokości punktów wzięte z bisa i łączysz.</p>",
 bledy=["B obrócony o inny kąt niż C. Trójkąt wychodzi krzywy. Przy kresce nie kręć B osobno, tylko odłóż |A′B′| cyrklem na A′C₁′.",
        "Zmiana wysokości B₁″ albo C₁″ przy osi pionowej. Wysokości przenosisz poziomo.",
        "Dwa obroty jak na zajęciach. Pierwszy jest zbędny, a każdy obrót to szansa na błąd i strata czasu."],
)

ZADANIA[2] = dict(
 tytul="Zadanie 2. Przebicie graniastosłupa ABCD prostą l",
 arkusz="zad/k20-z2.png",
 sprawdz="Z2: dwa punkty przebicia, P na ścianie AB i Q na ścianie CD, PQ przerywane na obu rzutach, na π₂ l″ przerywana także od krawędzi A″ do P″",
 kroki=[
  ("r9-z2-k0.svg", "<b>Dane.</b> Graniastosłup prosty o podstawie ABCD na π₁ (wysokość 77,5 mm) i prosta l."),
  ("r9-z2-k1.svg", "<b>Krok 1.</b> Ściany boczne są pionowe, więc z góry każda jest kreską, czyli bokiem A′B′C′D′. Przez l prowadzisz płaszczyznę poziomo rzutującą β′ = l′. Tam, gdzie l′ przecina boki podstawy, masz P′ (na A′B′) i Q′ (na C′D′). Nic więcej nie trzeba konstruować."),
  ("r9-z2-k2.svg", "<b>Krok 2.</b> Odnoszące w górę na l″ dają P″ i Q″. Kontrola: oba punkty są między podstawami (50,1 i 46,6 mm nad π₁ przy H = 77,5 mm), więc prosta wchodzi i wychodzi ścianami bocznymi, a nie podstawami."),
  ("r9-z2-k3.svg", "<b>Krok 3. Widoczność.</b> PQ jest w środku bryły, więc przerywany na obu rzutach. Na π₂ ściana AB jest tylna (A′ i B′ najbliżej osi): przed P prosta idzie za graniastosłupem, przerywana od krawędzi nad A″. Za Q wychodzi przednią ścianą CD i jest widoczna. Krawędź nad B″ jest z tyłu, też przerywana. Na π₁ przerywany jest tylko P′Q′."),
  ("r9-z2-calosc.svg", "<b>Rozwiązanie.</b>"),
 ],
 wynik="P na ścianie AB (50,1 mm nad π₁), Q na ścianie CD (46,6 mm nad π₁). Oba punkty policzone leżą dokładnie w płaszczyznach ścian, a odcinek PQ w środku bryły.",
 analog=dict(
  tresc="Graniastosłup prosty o podstawie A(20; 20; 0), B(62; 8; 0), C(80; 40; 0), D(36; 58; 0) na π₁, wysokość 70 mm. Prosta l przez punkty (0; 16; 62) i (100; 60; 20). Wyznacz punkty przebicia i widoczność.",
  rys="r9-z2a-calosc.svg",
  odp="P na ścianie DA, 52,6 mm nad π₁; Q na ścianie CD, 33,9 mm nad π₁. PQ przerywany, krawędź nad B″ przerywana, reszta prostej widoczna.",
 ),
 metoda="<p>Graniastosłup stojący na π₁ to najprostszy przypadek przebicia. Ściany są pionowe, więc punkty przebicia czytasz z rzutu poziomego od razu, bez przekroju. Płaszczyzna pomocnicza β′ = l′ jest tu formalnością, ale opisz ją na arkuszu. Gdyby punkt po odniesieniu wypadł nad górną podstawą, prosta przebija podstawę: wtedy szukasz przebicia z płaszczyzną górnej podstawy na π₂, gdzie jest ona kreską.</p>",
 bledy=["Szukanie przekroju płaszczyzną pionowo rzutującą α″ = l″. Zadziała, ale przy pionowych ścianach to dwa razy więcej roboty.",
        "Brak kontroli wysokości po odniesieniu. Punkt nad górną podstawą nie leży na ścianie bocznej.",
        "Cała prosta poza PQ narysowana ciągłą. Na π₂ kawałek przed tylną ścianą jest za bryłą."],
)

ZADANIA[1] = dict(
 tytul="Zadanie 1. Przenikanie graniastosłupa sześciokątnego z trójkątnym",
 arkusz="zad/k20-z1.png",
 sprawdz="Z1: 12 punktów i jedna zamknięta łamana, bo krawędź MM₁ omija sześciokątny; na π₁ linia leży na bokach sześciokąta, na π₂ ciągłe są tylko 3-10-11-4 i odcinki na kresce K″M″",
 kroki=[
  ("r9-z1-k0.svg", "<b>Dane.</b> Graniastosłup sześciokątny prosty (podstawa ABCDEF na π₁, wysokość 90 mm) i graniastosłup trójkątny leżący poziomo: krawędzie KK₁, LL₁, MM₁ są równoległe do x₁₂. K i M są na tej samej wysokości, dlatego K″ ≡ M″."),
  ("r9-z1-k1.svg", "<b>Krok 1.</b> Ściany sześciokątnego są pionowe, więc na π₁ każda jest bokiem sześciokąta. K′K₁′ przecina boki F′A′ i B′C′: punkty 1′ i 2′. L′L₁′ przecina E′F′ i C′D′: 3′ i 4′. M′M₁′ biegnie przed sześciokątem i go omija. Już teraz wiesz, że wyjdzie jedna zamknięta łamana, a nie dwie."),
  ("r9-z1-k2.svg", "<b>Krok 2.</b> Odnoszące w górę: 1″ i 2″ na K″K₁″, 3″ i 4″ na L″L₁″."),
  ("r9-z1-k3.svg", "<b>Krok 3.</b> Teraz krawędzie pionowe sześciokątnego, na π₁ każda jest punktem. A′ i B′ leżą za K′K₁′, więc ich krawędzie mijają trójkątny. F′, C′, E′, D′ leżą w pasie między K′K₁′ a M′M₁′, więc każda z tych krawędzi przebija dwie ściany. Dolna ściana KMM₁K₁ jest pozioma i na π₂ jest kreską K″M″. Punkty 5″–8″ odczytujesz na niej od razu."),
  ("r9-z1-k4.svg", "<b>Krok 4.</b> Ściany KL i LM są skośne, więc górnych punktów nie odczytasz wprost. Prowadzisz w ścianie prostą pomocniczą: na π₁ z K′ przez F′ do L′L₁′, odnosisz jej koniec na L″L₁″ i łączysz z K″. Ta prosta przecina krawędź nad F″ w 9″. Tak samo C (z K₁′) daje 12″, a w ścianie LM proste z L′ przez E′ i z L₁′ przez D′ do M′M₁′ dają 10″ i 11″."),
  ("r9-z1-k5.svg", "<b>Krok 5.</b> Łączysz punkty, które leżą na tej samej ścianie obu brył: 9-1-5-6-7-8-2-12-4-11-10-3-9. Odcinki 5-6, 6-7 i 7-8 leżą na kresce dolnej ściany."),
  ("r9-z1-k6.svg", "<b>Krok 6.</b> Na π₁ cała linia przenikania leży na bokach sześciokąta F′A′, E′F′, D′E′, C′D′ i B′C′, bo jego ściany są pionowe. Tu nic nie konstruujesz."),
  ("r9-z1-k7.svg", "<b>Krok 7. Widoczność na π₂.</b> Odcinek jest widoczny tylko wtedy, gdy leży na ścianie widocznej w obu bryłach. Do przodu patrzą ściany EF, DE, CD sześciokątnego i LM trójkątnego, do tyłu FA, BC i KL. Stąd 3-10, 10-11 i 11-4 ciągłe, a 9-1, 9-3, 12-2 i 12-4 przerywane. Krawędź nad F″ jest przerywana od 9″ do wysokości L″, bo zasłania ją trójkątny. Fragmentów krawędzi w środku drugiej bryły nie rysujesz."),
  ("r9-z1-calosc.svg", "<b>Rozwiązanie.</b>"),
 ],
 wynik="jedna zamknięta łamana z 12 punktów: 9-1-5-6-7-8-2-12-4-11-10-3-9. Wysokości nad π₁: 1, 2 i 5–8 na 17,7 mm, 3 i 4 na 70,0 mm, 9 i 12 na 54,4 mm, 10 i 11 na 34,7 mm. Policzone osobno: każdy odcinek leży na wspólnej ścianie obu brył, każdy punkt ma dokładnie dwóch sąsiadów.",
 analog=dict(
  tresc="Graniastosłup sześciokątny prosty: A(30; 24), B(60; 24), C(75; 50), D(60; 76), E(30; 76), F(15; 50) na π₁, wysokość 90 mm. Graniastosłup trójkątny o krawędziach równoległych do x₁₂ od x = 0 do x = 92, przekrój: K(y 34; z 50), L(y 62; z 78), M(y 84; z 30). Wyznacz linię przenikania i widoczność. Uwaga: tu żadna ściana trójkątnego nie jest pozioma.",
  rys="r9-z1a-calosc.svg",
  odp="Znowu 12 punktów i jedna łamana, bo MM₁ omija sześciokątny. Kolejność: 5-1-6-8-10-12-2-11-4-9-7-3-5. Każda krawędź F, E, D, C przebija dwie skośne ściany, więc prostych pomocniczych jest osiem.",
 ),
 metoda="<p>Zaczynasz od rzutu, na którym jedna bryła jest „płaska”: ściany graniastosłupa stojącego na π₁ to boki podstawy, więc punkty krawędzi poziomych masz z π₁ od ręki. Zostają krawędzie pionowe: każda, która wypada w pasie między krawędziami trójkątnego, przebija dwie jego ściany. Gdy ściana jest skośna, wysokość dostajesz prostą pomocniczą w tej ścianie. Szybciej bywa dorysować rzut boczny, w którym trójkątny jest trójkątem, a krawędzie pionowe przecinasz z nim wprost. Wybierz jedną metodę i trzymaj się jej.</p>",
 bledy=["Pominięcie krawędzi pionowych F, C, E, D. Bez nich łamana się nie zamyka.",
        "Łączenie punktów na skróty, np. 1 z 3. Odcinek biegnie po ścianie, więc oba końce muszą leżeć na tej samej ścianie obu brył.",
        "Prosta pomocnicza poprowadzona prostopadle do x₁₂. Na π₂ pokrywa się wtedy z krawędzią i nic nie daje.",
        "Szukanie punktów na M′M₁′. Ta krawędź omija sześciokątny i dlatego jest jedna łamana, nie dwie."],
)


def zadanie(n, z):
    h = [f'<h3 id="r9-z{n}">{z["tytul"]}</h3>']
    h.append(f'<details><summary>Arkusz</summary><a href="{z["arkusz"]}"><img src="{z["arkusz"]}" alt="arkusz zadanie {n}"></a></details>')
    h.append('<h4>a) Rozwiązanie krok po kroku</h4>')
    for plik, podpis in z["kroki"]:
        kl = "krok calosc" if "calosc" in plik else "krok"
        h.append(f'<figure class="{kl}"><figcaption>{podpis}</figcaption><img src="rys/{plik}" alt="zadanie {n}: {plik}"></figure>')
    h.append(f'<div class="wyn"><b>Odpowiedź:</b> {z["wynik"]}</div>')
    a = z["analog"]
    h.append(f'<h4>b) Zadanie analogiczne</h4><div class="zad">{a["tresc"]}<details><summary>Odpowiedź</summary>'
             f'<p>{a["odp"]}</p><img src="rys/{a["rys"]}" alt="zadanie analogiczne {n}"></details></div>')
    h.append(f'<h4>c) Metoda i typowe błędy</h4>{z["metoda"]}<ul class="bl">' + "".join(f"<li>{b}</li>" for b in z["bledy"]) + "</ul>")
    return "".join(h)


def sekcja():
    nr = sorted(ZADANIA)
    h = [f'<section id="r9"><h2>{TYTUL}</h2>']
    h.append('<p class="spr"><b>Sprawdź swoją pracę:</b> ' + " · ".join(ZADANIA[n]["sprawdz"] for n in nr) + '.</p>')
    h.append('<p class="intro">' + " · ".join(f'<a href="#r9-z{n}">Zadanie {n}</a>' for n in nr) + '</p>')
    for n in nr:
        h.append(zadanie(n, ZADANIA[n]))
    h.append('<p class="top"><a href="#spis">↑ spis treści</a></p></section>')
    return "".join(h)
