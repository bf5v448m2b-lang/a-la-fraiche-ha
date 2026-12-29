# Instrukcja

Chłodek zamyka twoje rolety, zanim słońce za bardzo nagrzeje dom. Mówi ci też, kiedy otworzyć okna, aby go ochłodzić.

![Pięć kroków: instalacja, pytania kreatora, opis pokoi, obserwacja, włączenie rzeczywistego sterowania](../images/pl/parcours.svg)

## 1. Zanim zaczniesz

- **Wypróbuj rolety.** Otwórz i zamknij każdą z Home Assistant. Jej stan powinien zmienić się na ekranie.
- **Weź miarkę i kompas w telefonie.** Przydadzą się do opisu okien.
- **Pomiń osłony wrażliwe na wiatr**: markizy i żaluzje fasadowe.

Odwilż już steruje twoim ogrzewaniem? Nie instaluj Chłodka: Odwilż zawiera tę samą ochronę. Kreator przypomni ci o tym i powie, gdzie ją znaleźć.

## 2. Pytania kreatora: dom

| Pytanie | Co odpowiedzieć |
|---|---|
| Serwis pogodowy | Taki, który podaje prognozy **godzinowe**. Kreator to sprawdza |
| Temperatura maksymalna | Taka sama dla całego domu: na początku 25 °C |
| Termometr zewnętrzny | Opcjonalnie. W cieniu, inaczej pokazuje za dużo. Gdy przestanie odpowiadać, zastępuje go prognoza pogody |
| Czujnik zachmurzenia | Opcjonalnie. Bez niego wystarczy prognoza pogody |
| Klimatyzatory | Pole widoczne, jeśli jakieś są. Przez 12 godzin po ich pracy integracja nie doradza otwierania okien |
| Dodaj stronę do paska bocznego | Zostaw zaznaczone: znajdziesz tam podsumowanie całego domu |

## 3. Pytania kreatora: powiadomienia

![Letnia noc: prognoza o 21:00, wiadomość o 22:15, by otworzyć okna, wiadomość o 7:00, by je zamknąć](../images/pl/soiree.svg)

Wiadomości przychodzą tylko wtedy, gdy wietrzenie ma sens.

- **Prognoza wieczorna**: podaje obie godziny z wyprzedzeniem. Wybierasz, kiedy ją dostać, między 17:00 a 23:00. Jeśli okna trzeba otworzyć wcześniej, przychodzi 30 minut przed porą otwarcia.
- **Powiadomienie, by otworzyć okna**: przychodzi, gdy na zewnątrz jest naprawdę chłodniej.
- **Powiadomienie, by zamknąć okna**: przychodzi 30 minut przed godziną zamknięcia. Znika po 2 godzinach.

Dla dwóch ostatnich wybierasz: wyłączone, zwykłe lub pilne. Powiadomienie **pilne** wyświetla się nawet w trybie skupienia.

![Zależnie od godziny: zwykłe są nocą wyłączone, pilne przychodzą wtedy jako zwykłe](../images/pl/heures-notifications.svg)

Na stronie Ustawienia każdy rodzaj ma swój przełącznik:

- **Włączone** (pomarańczowy dzwonek): dostajesz powiadomienia o każdej porze.
- **Ograniczone** (niebieski dzwonek z literą Z): są wyłączone w godzinach wyświetlonych poniżej.

Na początku oba rodzaje są ograniczone od 23:00 do 7:00. Dla pilnych są jeszcze dwa ustawienia:

- Przycisk „+” dodaje drugi przedział godzin, na przykład na czas pracy.
- **Zastąp je zwykłymi**: na początku włączone. W tych godzinach i tak dostajesz wiadomość, ale jako zwykłe powiadomienie. Po wyłączeniu nie dostajesz nic.

## 4. Opis pokoi

Wejdź w **Ustawienia, Urządzenia oraz usługi, Chłodek**. Wybierz **Dodaj pokój**, raz dla każdego pokoju.

| Pytanie | Co odpowiedzieć |
|---|---|
| Nazwa pokoju | Taka, jakiej używasz: „Salon”, „Sypialnia” |
| Termometr | W cieniu, z dala od szyby, grzejnika i urządzeń, które grzeją |
| Obszar w Home Assistant | Zostaw puste: integracja użyje obszaru o tej samej nazwie, a jeśli go nie ma, obszaru termometru |
| Powierzchnia podłogi | W m² |
| Bezwładność cieplna | Patrz niżej |

### Wybór bezwładności

Bezwładność mówi, czy pokój długo trzyma ciepło lub chłód. Zobacz, z czym styka się powietrze w pokoju.

| Wybór | Twój pokój |
|---|---|
| Lekka | Szkielet drewniany, poddasze użytkowe, wszędzie płyty gipsowe, parkiet na legarach |
| Średnia | Ściany ocieplone od wewnątrz, podłoga z płytek |
| Ciężka | Ściany z kamienia, cegły lub betonu bez izolacji od strony pokoju, gruba wylewka |

Nie wiesz? Wybierz „Średnia”.

## 5. Opis każdego okna

![Pomiar szyb bez ramy, potem odczyt kierunku z kompasu, twarzą do szyby](../images/pl/mesurer-fenetre.svg)

### Pomiar szyby

Zmierz samo szkło, bez ramy: szerokość × wysokość, w metrach. Zsumuj szyby jednego okna. Szyba 50 cm na 120 cm daje 0,5 × 1,2 = 0,6 m².

Jeśli znasz tylko wymiary okna z ramą, pomnóż jego powierzchnię przez 0,7.

### Ustalanie kierunku

W pokoju stań twarzą do okna i patrz na zewnątrz, prosto przed siebie. Kierunek, który pokazuje kompas, jest kierunkiem okna. Trzymaj telefon z dala od metalu i rolety, bo zakłócają pomiar.

Bez kompasu otwórz plan swojej ulicy z północą u góry. Okno skierowane w dół planu wychodzi na południe.

Wybierz jeden z 8 kierunków albo podaj stopnie: północ 0, wschód 90, południe 180, zachód 270.

### W ścianie lub w dachu

Wybierz „W dachu” dla okna pochyłego. Latem dostaje ono znacznie więcej słońca niż okno w ścianie.

### Przeszkoda (opcjonalnie)

- **Dom lub drzewa naprzeciwko**: wypełnij „Słońce zasłonięte poniżej”.
- **Balkon lub okap dachu**: wypełnij „Słońce zasłonięte powyżej”.

Przeszkodę podaje się w stopniach nad horyzontem. Dom naprzeciwko, którego dach wystaje 4 m powyżej środka twojego okna, w odległości 10 m, zasłania słońce poniżej około 22°. Jeśli nie masz pewności, zostaw puste.

### Steruj tą roletą

Odznacz to pole dla rolety, której integracja ma nigdy nie ruszać. Mimo to uwzględnia ona słońce wpadające przez to okno.

Jedna roleta może zasłaniać kilka okien w pokoju. Podaj je wszystkie z tą roletą: będzie tylko jedna decyzja.

## 6. Obserwacja przez kilka dni

Na początku **Rzeczywiste sterowanie** jest wyłączone: żadna roleta się nie rusza. Otwórz **Chłodek** w pasku bocznym.

![Strona Ustawienia: stan i ostatnia decyzja, główne ustawienia, potem każdy pokój](../images/pl/page-reglages.svg)

W słoneczny dzień sprawdź dwie rzeczy:

- **Roleta zamknęłaby się trochę wcześniej, niż słońce padnie na szybę.** Jeśli nie, popraw kierunek.
- **Przewidywane maksimum przypomina rzeczywistość**, przy otwartych roletach. Poprawia się z pomiarami.

## 7. Włączenie rzeczywistego sterowania

1. Wyłącz automatyzacje, które już zamykają te rolety z powodu słońca.
2. Włącz **Rzeczywiste sterowanie** w dzień, gdy jesteś w domu.

Zawsze możesz samodzielnie ruszyć roletą. Integracja zostawia ją wtedy w spokoju na 2 godziny lub dłużej.

## 8. Rano, wieczorem i nieobecność (opcjonalnie)

Te funkcje są na stronie Ustawienia, na początku wyłączone. Dotyczą sterowanych rolet, podzielonych na strefy. Dopóki **Rzeczywiste sterowanie** jest wyłączone, działają tylko w symulacji.

| Przełącznik | Co robi |
|---|---|
| **Poranne otwieranie rolet** | Otwiera rolety o wybranej godzinie, nigdy przed wschodem słońca |
| **Zamknij przy zbyt mocnym słońcu** | Roleta otwarta ręcznie rano zamyka się raz, po 20 minutach, jeśli słońce zbytnio grzeje. Otwarta ponownie, pozostaje otwarta |
| **Wieczorne zamykanie rolet** | Zamyka raz na wieczór. Możesz ustawić przesunięcie, **przed** zachodem słońca lub **po** nim |
| **Tylko gdy nikogo nie było** | Wieczorem zamyka tylko wtedy, gdy od 4:00 rano nikt nie ruszył żadną roletą na miejscu i w domu nie było nikogo z wybranych osób |
| **Nie ma mnie w domu** | Rolety strefy nieobecności pozostają zamknięte do twojego powrotu. **Zakończ w wybranym dniu**: nieobecność wyłącza się sama w wybranym dniu i o wybranej godzinie |

- Jeśli rano ruszysz roletą, poranne otwieranie ją pominie. Jeśli słońce zaraz znów zamknęłoby roletę, otworzy się ona dopiero, gdy słońce zejdzie z szyby.
- **Drzwi balkonowe i tarasowe:** jeśli roleta ma pozostać otwarta, gdy wychodzisz, odznacz **Steruj tą roletą**. Nigdy nie zostanie zamknięta.
- Zamknięta roleta przepuszcza mniej powietrza: pamiętaj o tym w wieczory wietrzenia.

| Strefa | Jej rolety |
|---|---|
| **Strefa dzienna** | Otwierają się rano o godzinie ustawionej dla strefy dziennej, zamykają się wieczorem |
| **Strefa nocna** | Otwierają się o osobno ustawionej godzinie, zamykają się wieczorem |
| **Strefa nieobecności** | Zamknięte przez całą nieobecność. Pozostałe działają jak zwykle |

Na początku rolety pokoi o nazwie „sypialnia” są w strefie nocnej, pozostałe w strefie dziennej, a wszystkie w strefie nieobecności. Aby zmienić strefy albo wybrać osoby, których obecność się liczy: **Konfiguruj**, **Strefy rolet i nieobecność**. Jeśli wybierzesz osoby, integracja uznaje, że cię nie ma, gdy żadnej z nich nie ma w domu od 30 minut.

Jeśli roletami już steruje Odwilż, zostaw te przełączniki wyłączone.

## Na co dzień

![Strona Wietrzenie: najbliższa pora wietrzenia, potem szczegóły każdego pokoju](../images/pl/page-aeration.svg)

Wietrz, kiedy możesz. Jeśli nie otworzysz okien, rolety chronią dom tak samo.

### Za ciemno lub za gorąco

- **Roleta zamyka się zbyt często?** Podnieś temperaturę o stopień albo wybierz **Światło**.
- **Dom nadal jest za gorący?** Obniż temperaturę albo wybierz **Chłód**.

### Wszystkie ustawienia

| Ustawienie | Skutek |
|---|---|
| **Ochrona przed słońcem** | Zamyka i otwiera rolety zgodnie z budżetem słońca |
| **Priorytet** | **Światło**: zamyka rzadziej i dopuszcza 1 °C powyżej twojego limitu. **Równowaga**: ustawienie początkowe. **Chłód**: przyjmuje limit niższy o 1 °C |
| **Porady dotyczące wietrzenia** | Wyłącza lub przywraca wszystkie powiadomienia o wietrzeniu |
| **Przygotuj dom na upały** | Uwzględnia prognozy na 7 dni zamiast na 48 godzin, aby wietrzyć już w noce poprzedzające upał |
| **Godzina wysłania prognozy** | Na początku 21:00 |
| **Izolacja nocna** | Przy zimnej pogodzie zamyka wieczorem i otwiera rano. Na początku wyłączona |
| **Najwcześniejsze otwarcie rolet** | Godzina, przed którą żadna roleta nie jest otwierana rano |
| **Najwcześniejsze otwarcie rolet w sypialniach** | To samo dla sypialni. Na początku 9:00 |

## W razie problemów

- **Roleta się nie rusza.** Przeczytaj powód wyświetlony przy pokoju, potem sprawdź, czy **Rzeczywiste sterowanie** jest włączone. Jeśli ruszysz roletą, integracja zostawia ją w spokoju na 2 godziny lub dłużej.
- **Naprawa zgłasza roletę.** Po dwóch próbach roleta nie osiągnęła żądanego położenia. Uruchom ją z Home Assistant, aby sprawdzić silnik i łączność.
- **Naprawa zgłasza pogodę.** Brakuje prognoz od 3 godzin. Sprawdź serwis pogodowy. Bez prognoz nie zamyka się żadna kolejna roleta.
- **Nic się nie zamyka, choć na zewnątrz jest przyjemnie, a w środku gorąco.** Zobacz [Przy zimnej pogodzie](HOW_IT_WORKS.md#przy-zimnej-pogodzie).
