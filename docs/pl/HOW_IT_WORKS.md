# Jak podejmowane są decyzje

## Budżet słońca

Pokój może przyjąć określoną ilość słońca, zanim przekroczy twój limit. To jego budżet. Jest duży, gdy jest chłodno, i zerowy podczas fali upałów.

![Budżet słońca: przy otwartych roletach pokój przekracza limit, przy zamkniętych wybranych roletach pozostaje poniżej](../images/pl/budget-soleil.svg)

Przy każdym obliczeniu integracja:

1. przewiduje temperaturę pokoju na 48 godzin, przy otwartych roletach;
2. wpuszcza słońce, jeśli limit nie zostanie przekroczony;
3. w przeciwnym razie zamyka w obliczeniach jedną roletę po drugiej, zaczynając od tej, która zatrzymuje najwięcej ciepła na godzinę półmroku;
4. zatrzymuje się, gdy tylko limit jest zachowany albo gdy dalsze zamykanie prawie nic nie daje.

Dwudniowy horyzont ma znaczenie. Ciepło zgromadzone dziś będzie w domu jeszcze jutro: w przeddzień fali upałów integracja zamyka rolety wcześniej, niż wynikałoby z samego bieżącego dnia.

## Co wchodzi do prognozy

- **Słońce**: jego położenie, obliczone dla twojego miejsca, kierunek okna, jego powierzchnia, nachylenie, ewentualna przeszkoda.
- **Chmury**: przewidywany procent. Jeśli twój serwis pogodowy go nie podaje, integracja wylicza go z zapowiadanej pogody.
- **Szyba**: zwykłe podwójne szyby przepuszczają około 60% słońca. Przy zamkniętej rolecie zostaje około 10%.
- **Powietrze zewnętrzne**: prognozy, skorygowane twoim termometrem zewnętrznym na pierwsze godziny.
- **Pokój**: jego obecna temperatura i to, czego integracja się o nim nauczyła.

### Twoje okna: prognoza nigdy nie zakłada, że są otwarte

Prognoza jest liczona przy zamkniętych oknach. Nikt nie wietrzy każdej nocy, przez całą noc i w każdym pokoju: ochrona nigdy na to nie liczy.

Jeśli wietrzysz, termometry to pokazują. Obliczenia uwzględniają to po 5 minutach, pokój po pokoju, i słońce może wchodzić dłużej. Jeśli pokój potem się nagrzeje, roleta się zamyka.

## Przy zimnej pogodzie

Jeśli przewidywana temperatura zewnętrzna jest średnio niższa niż 12 °C w ciągu 48 godzin, żadna roleta nie zamyka się z powodu słońca. Każdy promień zmniejsza ogrzewanie.

Ta reguła nie zna wyjątków. Pokój z dużymi oknami może więc przekroczyć limit w zimny, słoneczny dzień. Otwórz okno na kilka minut albo samodzielnie zamknij roletę: integracja uszanuje twoją decyzję.

## Gdy zapowiadany jest silny upał

Ochrona przyjmuje limit niższy o 1 °C, jeśli w ciągu trzech dni prognoza przewiduje jeden dzień z 30 °C albo dwa dni z 25 °C, po których następują noce z 16 °C lub więcej. Przy priorytecie **Chłód** limit jest już obniżony: nic się nie zmienia.

## Gdy roleta się rusza

Integracja przelicza wszystko co 5 minut i przy każdym ruchu rolety.

| Sytuacja | Decyzja |
|---|---|
| Plan wymaga zamknięcia | Zamknięcie 30 minut przed nadejściem słońca |
| Słońce nie pada już na okno | Ponowne otwarcie |
| Zamknięcie nie jest już potrzebne, choć słońce jeszcze świeci na okno | Ponowne otwarcie, jeśli obliczenia potwierdzają to przez 60 minut i zostało co najmniej 60 minut słońca |
| Słońce zaszło | Żadnego ponownego otwarcia przed rankiem, o godzinie **Najwcześniejsze otwarcie rolet** |
| Ruszasz roletą | Integracja zostawia ją w spokoju na 2 godziny |
| Otwierasz ponownie roletę, która chroniła pokój | Pozostaje otwarta, aż słońce zejdzie z szyby |

Bez porannego otwierania integracja otwiera ponownie tylko rolety, które sama zamknęła. Jeśli roletę zamkniesz ty albo inny system, pozostaje zamknięta.

Aby oszczędzać silniki, między dwoma ruchami rolety mija co najmniej 20 minut. Integracja rusza każdą roletą najwyżej 6 razy dziennie.

## Gdy brakuje informacji

| Czego brakuje | Co robi integracja |
|---|---|
| Termometru pokoju: nie odpowiada lub od 6 godzin pokazuje to samo | Bierze ostatni pomiar nie starszy niż 24 godziny, w przeciwnym razie średnią z innych pokoi, a w ostateczności oszacowanie na podstawie pogody. Mówi o tym wyświetlony powód |
| Prognoz | Ostatnie otrzymane służą 6 godzin. Potem nie zamyka się żadna kolejna roleta. Naprawa pojawia się po 3 godzinach |
| Rolety: jest niedostępna lub w ruchu | Czeka |
| Reakcji rolety w ciągu 3 minut | Jedna nowa próba, potem naprawa |

## Czego integracja się uczy

Na początku szacuje każdy pokój na podstawie jego powierzchni i bezwładności cieplnej. Potem co trzy godziny porównuje zmierzoną temperaturę ze swoją prognozą. Koryguje trzy wartości:

- szybkość, z jaką temperatura pokoju podąża za zewnętrzną;
- nagrzewanie powodowane przez wpadające słońce;
- ciepło dostarczane przez mieszkańców i urządzenia.

Potrzeba kilku tygodni ciepłej lub gorącej pogody. Najstarsze pomiary liczą się coraz mniej.

Jeśli zmienisz okno, powierzchnię pokoju albo jego bezwładność cieplną, nauka tego pokoju zaczyna się od zera.

## Czego integracja się nie uczy

- **Niczego, gdy może działać ogrzewanie.** Jeśli średnia temperatura zewnętrzna z 24 godzin jest niższa niż 14 °C, pomiary są odrzucane.
- **Otwartych okien.** Pomiary z godzin, gdy zalecane jest wietrzenie, są odrzucane, tak jak każda zmiana zbyt odległa od prognozy. Lekko uchylone okno może pozostać niezauważone.
- **Twoich nawyków.** Nie zgaduje twojego rozkładu dnia ani preferencji. Limit i priorytet pozostają twoim wyborem.
- **Twoich wymiarów.** Błędna powierzchnia lub kierunek nie są korygowane. Kierunek sprawdzisz po godzinie, o której słońce dociera do szyby.
- **Klimatyzacji.** Wskaż swoje klimatyzatory w **Konfiguruj**: pomiary z czasu ich pracy są odrzucane.

## Wietrzenie we właściwej chwili

Zamykanie rolet zatrzymuje ciepło na zewnątrz. Aby usunąć to, które już weszło, trzeba otworzyć okna, gdy powietrze zewnętrzne jest chłodniejsze.

Integracja radzi otworzyć, gdy spełnione są dwa warunki: pokój jest gorący albo będzie, a na zewnątrz jest co najmniej o 2 °C chłodniej. Radzi zamknąć, gdy powietrze zewnętrzne staje się prawie tak ciepłe jak w pokoju.

### Wietrzenie w nocy

Integracja wylicza jedną porę wietrzenia dla całego domu: od godziny, o której powietrze zewnętrzne zaczyna ochładzać pierwszy pokój, do tej, o której zaczęłoby go ogrzewać.

1. **Prognoza, wieczorem o 21:00** (do ustawienia od 17:00 do 23:00), podaje godzinę otwarcia i godzinę zamknięcia okien, nawet w środku nocy. Mówi też, co da otwarcie okien przed snem i ile kosztuje zamknięcie dopiero o 7:00. Jeśli noc pozostaje zbyt gorąca, radzi zostawić okna zamknięte.
2. **Powiadomienie, by otworzyć okna**, przychodzi po sprawdzeniu: dwa odczyty w odstępie 10 minut muszą pokazać co najmniej o 2 °C mniej na zewnątrz. Bez termometru zewnętrznego pomiar zastępuje prognoza pogody i potrzeba różnicy 3 °C.
3. **Powiadomienie, by zamknąć okna**, przychodzi 30 minut przed końcem, a wcześniej, jeśli powietrze nagrzewa się szybciej, niż przewidywano.

Ty wybierasz godziny, w których te powiadomienia są wyłączone. Po godzinie opóźnienia wiadomość mówi „Jeszcze nie”. Jeśli pora wietrzenia zaczyna się przed prognozą, dostaniesz wiadomość 30 minut wcześniej. Jeśli godzina zmieni się o co najmniej 30 minut w ciągu godziny po prognozie, dostaniesz jedną korektę.

Pokój, którego nie wietrzysz przez cztery zalecane noce z rzędu, przestaje wpływać na godziny i nie jest już wymieniany. Wraca, gdy tylko jego pomiary pokażą wietrzenie.

### Przygotowanie na silny upał

Wietrzenie uwzględnia prognozy na 7 dni, jeśli twój serwis pogodowy je podaje. Gdy temperatura w pokoju ma przekroczyć twój limit za kilka dni, integracja wylicza, ile zostanie do tego czasu z chłodu tej nocy. Jeśli zostaje co najmniej 0,5 °C, radzi wietrzyć już teraz i mówi dlaczego.

Dom o dużej bezwładności można wietrzyć kilka nocy wcześniej. Dom lekki straciłby cały chłód: strona zapowiada upał i mówi, że jest za wcześnie.

Gdy **Przygotuj dom na upały** jest wyłączone, wietrzenie uwzględnia prognozy na 48 godzin, tak jak rolety.

**Klimatyzacja.** Gdy pracuje i przez 12 godzin po tym, integracja nie doradza otwierania okien. Jeśli wcześniej podała godziny wietrzenia, wiadomość mówi, by trzymać okna zamknięte.

Integracja ostrzega przed zapowiadanym deszczem, burzą i silnym wiatrem. Hałas i ryzyko włamania musisz ocenić samodzielnie.

## Rano, wieczorem i nieobecność

Funkcje opcjonalne. Rano i wieczorem: strefy dzienna i nocna. Nieobecność ma pierwszeństwo przed resztą. Potem przez 2 godziny liczą się twoje ręczne ruchy.

| Funkcja | Reguła |
|---|---|
| Rano | Raz dziennie, w ciągu 2 godzin po ustawionej godzinie, po wschodzie słońca. Nie, jeśli od 4:00 ktoś już ruszył tą roletą |
| Wieczorem | Raz dziennie, w ciągu 2 godzin po porze zamykania. Roleta zamknięta na wieczór nie jest otwierana ponownie przed następnym dniem |
| Nieobecność | Rolety strefy nieobecności się zamykają. Po powrocie te, które zamknęła ta funkcja, otwierają się ponownie, w dzień i po ustawionej godzinie |

Ruch rolety zlecony przez Home Assistant nie świadczy o tym, że ktoś jest w domu.

Osoba o nieznanym położeniu liczy się jako obecna.

## Izolacja nocna

Ta funkcja jest na początku wyłączona. Gdy przewidywana średnia jest niższa niż 12 °C, zamyka rolety 30 minut po zachodzie słońca, aby zatrzymać ciepło. Otwiera je o wschodzie, najwcześniej o ustawionej przez ciebie godzinie. Otwiera tylko rolety, które sama zamknęła.

## Z Odwilżą

Obie integracje informują się o swoich poleceniach. Ruchu zleconego przez jedną druga nigdy nie bierze za twój.

Gdy **Rzeczywiste sterowanie** jest tutaj włączone, Odwilż nie chroni już tych rolet przed słońcem. Porankami, wieczorami i nieobecnością zajmuje się Odwilż: nie włączaj tych funkcji tutaj.

## Co jest poza jej zakresem

- Markizy, żaluzje fasadowe i inne osłony wrażliwe na wiatr.
- Położenia pośrednie: roleta w połowie zamknięta jest podatna na wiatr.
- Scenariusze życia codziennego: pobudka, kino domowe, zaplanowany wyjazd na urlop.
- Sterowanie klimatyzacją i wentylatorami.
