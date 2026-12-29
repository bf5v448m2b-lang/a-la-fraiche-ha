# In de koelte (À la fraîche) voor Home Assistant: rolluiken tegen de hitte, en wanneer je lucht

[English](../../README.md) · [Français](../../README.fr.md) · [Deutsch](../de/README.md) · **Nederlands** · [Italiano](../it/README.md) · [Español](../es/README.md) · [Polski](../pl/README.md)

<img src="../../custom_components/a_la_fraiche/brand/icon.png" width="128" alt="Pictogram: rolluiken overdag dicht, raam 's nachts open">

**Je rolluiken laten de zon binnen als dat nuttig is, en houden die buiten als de kamer te warm dreigt te worden.**

De integratie voorspelt de temperatuur van elke kamer 48 uur vooruit. Ze rekent met het weer, de zon op elk raam en de warmte die al in huis zit. Onder je limiet blijven de rolluiken open. Dreigt de limiet overschreden te worden, dan sluit ze de nodige rolluiken voordat de zon komt. Is de zon voorbij, dan gaan ze weer open.

![Het zonnebudget: met open rolluiken komt de kamer boven de limiet, met de gekozen rolluiken dicht blijft de kamer eronder](../images/nl/budget-soleil.svg)

- **Geen seizoen om in te stellen.** Bij koud weer mag de zon altijd binnen.
- **Wat jij doet, gaat voor.** Bedien je zelf een rolluik, dan laat de integratie het minstens 2 uur met rust.
- **Ochtend, avond, afwezigheid**, naar keuze: openen op jouw tijd, sluiten na zonsondergang, dicht houden als je weg bent.
- **Elke beslissing wordt uitgelegd**, in jouw taal, met de voorspelde temperatuur.
- **Luchten, van wanneer tot wanneer.** Heeft luchten zin, dan krijg je 's avonds een voorspelling, op de tijd die je kiest: wanneer je de ramen opent en sluit. Daarna komen er meldingen op het juiste moment, gebaseerd op metingen. De bescherming rekent er nooit op dat je lucht.

## Wat je nodig hebt

- Home Assistant 2026.12 of nieuwer.
- Gemotoriseerde rolluiken of luiken, zichtbaar in Home Assistant.
- Een weerdienst die voorspellingen per uur geeft.
- Bij voorkeur een thermometer per kamer.
- Het glasoppervlak en de oriëntatie van de ramen: [de handleiding](GUIDE.md) laat zien hoe je ze vindt.

## Installeren

[![Deze repository openen in de Marketplace van je Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=bf5v448m2b-lang&repository=a-la-fraiche-ha&category=integration)

1. Voeg bij **Instellingen, Marketplace** de repository toe via een link: `https://github.com/bf5v448m2b-lang/a-la-fraiche-ha`.
2. Installeer “Cool Spell (À la fraîche)” en herstart als Home Assistant erom vraagt.
3. Voeg de integratie toe bij **Instellingen, Apparaten & diensten**.

Verwarmt [Dooi](https://github.com/bf5v448m2b-lang/redoux-ha) je huis al? Installeer In de koelte dan niet erbij: Dooi bevat dezelfde bescherming.

## De eerste dagen: simulatie

In het begin beweegt er geen rolluik. De pagina **In de koelte** in de zijbalk toont per kamer wat de integratie zou doen. Ben je tevreden met de beslissingen, zet dan **Echt aansturen** aan.

## Beperkingen

- **Rolluiken zijn alleen open of dicht.** Geen tussenstanden, vanwege de wind.
- **Zonneschermen, buitenjaloezieën en alles wat niet tegen wind kan, zijn uitgesloten.** De integratie let niet op de wind.
- De integratie vermindert de hitte die binnenkomt. Tijdens een lange hittegolf kan de limiet toch overschreden worden, ook met gesloten rolluiken.
- Bètaversie: de integratie heeft nog geen volledige zomer echt rolluiken aangestuurd.

## Veelgestelde vragen

**Hoe sluit ik mijn rolluiken automatisch als het warm wordt?**
Beschrijf je ramen in de assistent. De integratie berekent wanneer de zon op elk raam komt. Ze sluit de rolluiken van tevoren, maar alleen als de kamer boven je limiet zou komen.

**Wat is het verschil met een automatisering die de zon volgt?**
Zo'n automatisering sluit zodra de zon op de gevel staat. Hier beslist de voorspelde kamertemperatuur: op een zachte dag komt het licht binnen.

**Wanneer zet ik 's nachts de ramen open om het huis te koelen?**
Een melding zegt wanneer je de ramen opent en sluit, gecontroleerd met je thermometers.

**Heb ik een account of onlinedienst nodig?**
Nee. Alles wordt bij jou thuis berekend, in Home Assistant.

## Documentatie

- [De geïllustreerde handleiding](GUIDE.md): installeren, meldingen instellen, ramen beschrijven, de pagina's gebruiken.
- [De werking](HOW_IT_WORKS.md): hoe de beslissingen worden genomen.
- [Het versielogboek](../../CHANGELOG.md).

## Licentie

[MIT](../../LICENSE): je mag de integratie vrij gebruiken, aanpassen en delen. Er is geen garantie.
