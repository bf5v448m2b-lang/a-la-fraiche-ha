# Hoe de beslissingen worden genomen

## Het zonnebudget

Een kamer kan een bepaalde hoeveelheid zon hebben voordat het er warmer wordt dan je limiet. Dat is het zonnebudget. Het is ruim als het koel is en nul tijdens een hittegolf.

![Het zonnebudget: met open rolluiken komt de kamer boven de limiet, met de gekozen rolluiken dicht blijft de kamer eronder](../images/nl/budget-soleil.svg)

Bij elke berekening doet de integratie het volgende:

1. ze voorspelt de temperatuur van de kamer 48 uur vooruit, met open rolluiken;
2. blijft de kamer onder de limiet, dan laat ze de zon binnen;
3. zo niet, dan sluit ze in de berekening het ene rolluik na het andere. Ze begint met het rolluik dat per uur schaduw de meeste warmte tegenhoudt;
4. ze stopt zodra de kamer onder de limiet blijft, of als nog een rolluik sluiten bijna niets oplevert.

Twee dagen vooruitkijken is belangrijk. De warmte die het huis vandaag opslaat, is er morgen nog. Daarom sluit de integratie de dag vóór een hittegolf eerder dan voor die dag alleen nodig zou zijn.

## Wat in de voorspelling meetelt

- **De zon**: de zonnestand op jouw locatie, en van elk raam de oriëntatie, het glasoppervlak, de helling en een eventueel obstakel.
- **De bewolking**: het voorspelde percentage. Geeft je weerdienst dat niet, dan leidt de integratie het af uit het verwachte weer.
- **Het glas**: gewoon dubbel glas laat ongeveer 60 % van de zon door. Met gesloten rolluik blijft er ongeveer 10 % over.
- **De buitenlucht**: de voorspellingen, voor de eerste uren gecorrigeerd met je buitenthermometer.
- **De kamer**: de huidige temperatuur en wat de integratie over deze kamer heeft geleerd.

### Je ramen: de integratie rekent nooit op open ramen

De voorspelling gaat uit van gesloten ramen. Niemand lucht elke nacht, de hele nacht en in elke kamer. Daarom rekent de bescherming er nooit op.

Heb je gelucht, dan is dat te zien aan de thermometers. De berekening houdt er na 5 minuten per kamer rekening mee, en de zon mag langer binnen. Warmt de kamer daarna op, dan gaat het rolluik dicht.

## Bij koud weer

Is de voorspelde buitentemperatuur gemiddeld over 48 uur lager dan 12 °C, dan gaat er geen rolluik dicht vanwege de zon. Met elke zonnestraal hoef je minder te stoken.

Deze regel kent geen uitzondering. Een kamer met veel glas kan dus op een koude, zonnige dag boven de limiet komen. Zet een paar minuten een raam open of sluit het rolluik zelf: de integratie laat het dan met rust.

## Als hitte is aangekondigd

De bescherming houdt 1 °C lager aan als er binnen drie dagen hitte wordt voorspeld. Dat is een dag van 30 °C, of twee dagen van 25 °C met daarna nachten van 16 °C of meer. Met de prioriteit **Koelte** is dat al zo: er verandert niets.

## Als een rolluik beweegt

De integratie rekent elke 5 minuten opnieuw en bij elke beweging van een rolluik.

| Situatie | Beslissing |
|---|---|
| Het plan vraagt om sluiten | Sluiten 30 minuten voordat de zon komt |
| De zon is van het raam | Weer openen |
| Sluiten is niet meer nodig terwijl de zon er nog is | Weer openen als dat 60 minuten zo blijft en er nog minstens 60 minuten zon komt |
| De zon is onder | Pas de volgende ochtend weer openen, op de tijd bij **Niet openen vóór** |
| Jij bedient een rolluik | De integratie laat het 2 uur met rust |
| Jij opent een rolluik dat de kamer beschermde | Het blijft open tot de zon van dat raam is |

Zonder de ochtendopening opent de integratie alleen de rolluiken die ze zelf heeft gesloten. Sluit jij of een ander systeem er een, dan blijft het dicht.

Om de motoren te sparen zit er 20 minuten tussen twee bewegingen. De integratie beweegt een rolluik hooguit 6 keer per dag.

## Als informatie ontbreekt

| Wat ontbreekt | Wat de integratie doet |
|---|---|
| De thermometer van een kamer: al 6 uur geen meting of steeds dezelfde waarde | Ze neemt de laatste meting als die minder dan 24 uur oud is. Anders het gemiddelde van de andere kamers, of een schatting op basis van de weersvoorspelling. Dat staat dan bij de reden |
| De voorspellingen | De laatst ontvangen voorspellingen gelden nog 6 uur. Daarna gaan er geen extra rolluiken dicht. Na 3 uur verschijnt er een reparatie |
| Een rolluik dat niet beschikbaar is of beweegt | Ze wacht |
| Een rolluik dat niet binnen 3 minuten reageert | Eén nieuwe poging, daarna een reparatie |

## Wat de integratie leert

In het begin maakt ze voor elke kamer een schatting op basis van het oppervlak en de bouwwijze. Daarna vergelijkt ze om de drie uur de gemeten temperatuur met de voorspelling. Ze corrigeert drie waarden:

- hoe snel de kamer de buitentemperatuur volgt;
- de opwarming door de zon die binnenkomt;
- de warmte van de bewoners en de apparaten.

Dat vraagt enkele weken zacht of warm weer. De oudste metingen tellen steeds minder mee.

Wijzig je een raam, het oppervlak of de bouwwijze van een kamer, dan begint het leren voor die kamer opnieuw.

## Wat ze niet leert

- **Niets als de verwarming kan werken.** Is het gemiddelde buiten over 24 uur lager dan 14 °C, dan worden de metingen genegeerd.
- **Open ramen.** Metingen die zijn gedaan als luchten wordt geadviseerd, worden genegeerd. Dat geldt ook voor schommelingen die te ver van de voorspelling liggen. Een raam op een kier kan onopgemerkt blijven.
- **Je gewoonten.** Ze raadt je tijden of voorkeuren niet. De limiet en de prioriteit blijven jouw keuzes.
- **Wat je zelf hebt opgemeten.** Een verkeerd oppervlak of een verkeerde oriëntatie wordt niet gecorrigeerd. De oriëntatie controleer je aan de tijd waarop de zon op het glas komt.
- **De airco.** Geef je airco's op bij **Configureren**: metingen die zijn gedaan als ze draaien, worden genegeerd.

## Luchten op het juiste moment

Gesloten rolluiken houden de hitte buiten. De warmte die al binnen is, raak je alleen kwijt door de ramen te openen als de buitenlucht koeler is.

De integratie adviseert te openen als aan twee voorwaarden is voldaan: de kamer is warm of wordt het, en het is buiten minstens 2 °C koeler. Ze adviseert te sluiten als de buitenlucht bijna even warm wordt als de kamer.

### 's Nachts luchten

De integratie berekent één periode voor het hele huis. Die begint als de buitenlucht een eerste kamer kan koelen en eindigt als de buitenlucht de kamer weer zou opwarmen.

1. **De voorspelling, 's avonds om 21:00** (instelbaar van 17:00 tot 23:00), geeft de tijd om te openen en de tijd om te sluiten, ook midden in de nacht. Je leest ook wat het oplevert om al bij het slapengaan te openen, en wat het kost om pas om 7:00 te sluiten. Blijft de nacht te warm, dan is het advies om de ramen dicht te houden.
2. **De melding om de ramen te openen** komt na controle: twee metingen met 10 minuten ertussen moeten laten zien dat het buiten minstens 2 °C koeler is. Zonder buitenthermometer gebruikt de integratie de weerdienst, en dan is 3 °C verschil nodig.
3. **De melding om de ramen te sluiten** komt 30 minuten voor het einde, of eerder als de lucht sneller opwarmt dan voorspeld.

Jij kiest de uren waarin deze meldingen uitgeschakeld zijn. Kun je een uur na de aangekondigde tijd nog niet openen, dan krijg je een bericht “Nog niet”. Begint een periode al vóór de voorspelling, dan krijg je 30 minuten vooraf bericht. Verandert een tijd met minstens 30 minuten in het uur na de voorspelling, dan krijg je één correctie.

Lucht je een kamer vier nachten achter elkaar niet terwijl dat wel werd geadviseerd, dan telt die kamer niet meer mee voor de tijden. De kamer telt weer mee zodra de metingen laten zien dat er gelucht is.

### Op een hittegolf anticiperen

Voor het luchten kijkt de integratie 7 dagen vooruit, als je weerdienst dat aanbiedt. Komt een kamer over een paar dagen boven je limiet, dan berekent de integratie hoeveel koelte van deze nacht dan nog over is. Is dat minstens 0,5 °C, dan adviseert ze nu al te luchten en zegt ze dat.

Een zwaar gebouwd huis kun je al meerdere nachten vooraf luchten. Een licht gebouwd huis zou alle koelte weer kwijtraken: de pagina kondigt de hitte aan en zegt dat het nog te vroeg is.

Staat **Op hitte anticiperen** uit, dan kijkt de integratie ook voor het luchten 48 uur vooruit, net als voor de rolluiken.

**Airco.** Zolang de airco draait en de 12 uur daarna krijg je geen advies om de ramen te openen. Had je al tijden om te luchten gekregen, dan zegt een bericht dat je de ramen dicht moet houden.

Wordt er regen, onweer of harde wind verwacht, dan staat dat in het bericht. Lawaai en het risico op inbraak moet je zelf inschatten.

## Ochtend, avond en afwezigheid

Deze functies zijn optioneel. Ochtend en avond gelden voor de woon- en slaapzone. Afwezigheid gaat altijd voor. Daarna telt wat jij doet: een rolluik dat je zelf bedient, laat de integratie 2 uur met rust.

| Functie | Regel |
|---|---|
| Ochtend | Eén keer per dag, binnen 2 uur na de ingestelde tijd, als de zon op is. Niet als je dit rolluik sinds 4:00 zelf hebt bediend |
| Avond | Eén keer per dag, binnen 2 uur na de sluitingstijd. Een rolluik dat voor de avond is gesloten, wordt niet geopend vóór de volgende dag |
| Afwezigheid | De rolluiken van de afwezigheidszone gaan dicht. Ben je terug, dan gaan de rolluiken die daarvoor dichtgingen weer open, overdag en na de ingestelde tijd |

Beweegt een rolluik door een commando van Home Assistant, dan telt dat niet als teken dat er iemand is geweest.

Is van een persoon niet bekend waar die is, dan telt die persoon als aanwezig.

## Nachtisolatie

Deze functie staat in het begin uit. Is het voorspelde gemiddelde lager dan 12 °C, dan gaan de rolluiken 30 minuten na zonsondergang dicht om de warmte vast te houden. Ze gaan bij zonsopgang weer open, maar niet vóór de tijd die je hebt ingesteld. De functie opent alleen rolluiken die ze zelf heeft gesloten.

## Met Dooi

De twee integraties laten elkaar weten welke commando's ze geven. Beweegt de ene een rolluik, dan denkt de andere nooit dat jij dat deed.

Staat **Echt aansturen** hier aan, dan gebruikt Dooi deze rolluiken niet meer tegen de zon. Ochtend, avond en afwezigheid regelt Dooi: zet die functies hier niet aan.

## Wat de integratie niet doet

- Zonneschermen, buitenjaloezieën en alles wat niet tegen wind kan.
- Tussenstanden: op een half gesloten rolluik krijgt de wind vat.
- Scènes voor het dagelijks leven: wekker, filmavond, vertrek op vakantie.
- Airco's en ventilatoren aansturen.
