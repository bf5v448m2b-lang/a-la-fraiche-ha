# Chłodek (À la fraîche) dla Home Assistant: rolety przeciw upałom i pora wietrzenia

[English](../../README.md) · [Français](../../README.fr.md) · [Deutsch](../de/README.md) · [Nederlands](../nl/README.md) · [Italiano](../it/README.md) · [Español](../es/README.md) · **Polski**

<img src="../../custom_components/a_la_fraiche/brand/icon.png" width="128" alt="Ikona: rolety zamknięte w dzień, okno otwarte w nocy">

**Twoje rolety wpuszczają słońce, gdy jest przydatne, i zatrzymują je, gdy pokój miałby się przegrzać.**

Integracja przewiduje temperaturę każdego pokoju na 48 godzin: pogoda, słońce na każdym oknie, już zgromadzone ciepło. Poniżej twojego limitu rolety pozostają otwarte. Jeśli limit ma zostać przekroczony, integracja zamyka potrzebne rolety, zanim dotrze do nich słońce. Gdy słońce odejdzie, otwiera je z powrotem.

![Budżet słońca: przy otwartych roletach pokój przekracza limit, przy zamkniętych wybranych roletach pozostaje poniżej](../images/pl/budget-soleil.svg)

- **Żadnych pór roku do ustawiania.** Przy zimnej pogodzie słońce zawsze wchodzi.
- **Twoje decyzje mają pierwszeństwo.** Jeśli ruszysz roletą, integracja zostawia ją w spokoju co najmniej na 2 godziny.
- **Rano, wieczorem, nieobecność**, jak wolisz: otwieranie o twojej godzinie, zamykanie po zachodzie słońca, rolety zamknięte, gdy cię nie ma.
- **Każda decyzja jest wyjaśniona**, w twoim języku, z przewidywaną temperaturą.
- **Od kiedy do kiedy wietrzyć.** Gdy wietrzenie ma sens, wieczorem o wybranej porze prognoza podaje, o której otworzyć i zamknąć okna. Potem powiadomienia przypominają o tym we właściwej chwili, na podstawie pomiarów. Ochrona przed słońcem nigdy nie zakłada, że wietrzysz.

## Czego potrzebujesz

- Home Assistant 2026.12 lub nowszy.
- Rolety zewnętrzne lub okiennice z napędem, widoczne w Home Assistant.
- Serwis pogodowy podający prognozy godzinowe.
- Najlepiej po jednym termometrze w każdym pokoju.
- Powierzchnia szyb i ich kierunek: [instrukcja](GUIDE.md) pokazuje, jak je znaleźć.

## Instalacja

[![Otwórz to repozytorium w Marketplace swojego Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=bf5v448m2b-lang&repository=a-la-fraiche-ha&category=integration)

1. W **Ustawienia, Marketplace** dodaj repozytorium z linku: `https://github.com/bf5v448m2b-lang/a-la-fraiche-ha`.
2. Zainstaluj „Cool Spell (À la fraîche)”, potem uruchom ponownie, jeśli Home Assistant o to poprosi.
3. Dodaj integrację w **Ustawienia, Urządzenia oraz usługi**.

[Odwilż](https://github.com/bf5v448m2b-lang/redoux-ha) już steruje twoim ogrzewaniem? Nie instaluj dodatkowo Chłodka: Odwilż zawiera tę samą ochronę.

## Pierwsze dni: symulacja

Na początku żadna roleta się nie rusza. Strona **Chłodek** w pasku bocznym pokazuje dla każdego pokoju, co zrobiłaby integracja. Gdy decyzje wydają ci się trafne, włącz **Rzeczywiste sterowanie**.

## Ograniczenia

- **Tylko rolety otwarte lub zamknięte.** Żadnych położeń pośrednich, z powodu wiatru.
- **Markizy, żaluzje fasadowe i inne osłony wrażliwe na wiatr są wykluczone.** Integracja nie sprawdza siły wiatru.
- Integracja ogranicza napływ ciepła. W czasie długiej fali upałów limit może zostać przekroczony mimo zamkniętych rolet.
- Wersja beta: nie ma jeszcze za sobą całego lata rzeczywistego sterowania.

## Częste pytania

**Jak automatycznie zamykać rolety, gdy robi się gorąco?**
Opisz okna w kreatorze. Integracja oblicza, kiedy słońce dotrze do każdej szyby. Zamyka roletę wcześniej, ale tylko wtedy, gdy pokój przekroczyłby twój limit.

**Czym to się różni od automatyzacji według położenia słońca?**
Automatyzacja zamyka rolety, gdy tylko słońce padnie na elewację. Tutaj decyduje prognozowana temperatura pokoju: w łagodny dzień światło wpada do środka.

**Kiedy otwierać okna w nocy, żeby schłodzić dom?**
Wiadomość podaje, o której otworzyć i zamknąć okna, a twoje termometry to potwierdzają.

**Czy potrzebne jest konto lub usługa online?**
Nie. Wszystko jest obliczane u ciebie, w Home Assistant.

## Dokumentacja

- [Ilustrowana instrukcja](GUIDE.md): instalacja, ustawienia powiadomień, opis okien, korzystanie ze stron.
- [Jak to działa](HOW_IT_WORKS.md): jak podejmowane są decyzje.
- [Historia zmian](../../CHANGELOG.md).

## Licencja

[MIT](../../LICENSE): możesz swobodnie używać integracji, zmieniać ją i udostępniać. Jest udostępniana bez gwarancji.
