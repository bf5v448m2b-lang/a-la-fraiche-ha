# Handleiding

In de koelte sluit je rolluiken voordat de zon het huis te veel opwarmt. Je krijgt ook te horen wanneer je de ramen kunt openen om het huis af te koelen.

![De vijf stappen: installeren, vragen beantwoorden, de kamers beschrijven, observeren, “Echt aansturen” aanzetten](../images/nl/parcours.svg)

## 1. Voor je begint

- **Test je rolluiken.** Open en sluit elk rolluik vanuit Home Assistant. De status moet op het scherm veranderen.
- **Pak een meetlint en het kompas van je telefoon.** Je hebt ze nodig om de ramen te beschrijven.
- **Laat alles weg wat niet tegen wind kan**: zonneschermen en buitenjaloezieën.

Verwarmt Dooi je huis al? Installeer In de koelte dan niet: Dooi bevat dezelfde bescherming. De assistent herinnert je daaraan en vertelt waar je die vindt.

## 2. Vragen van de assistent: het huis

| Vraag | Wat vul je in? |
|---|---|
| Weerdienst | Een weerdienst die voorspellingen **per uur** geeft. De assistent controleert dat |
| Maximumtemperatuur | Dezelfde voor het hele huis: standaard 25 °C |
| Buitenthermometer | Optioneel. In de schaduw, anders geeft hij te warm aan. Reageert hij niet meer, dan neemt de weerdienst het over |
| Bewolkingssensor | Optioneel. Heb je er geen, dan is de weerdienst genoeg |
| Airco's | Voorgesteld als je ze hebt. Tot 12 uur nadat ze gedraaid hebben, krijg je geen advies om de ramen te openen |
| Pagina toevoegen aan de zijbalk | Laat aangevinkt: hier zie je het hele huis in één overzicht |

## 3. Vragen van de assistent: de meldingen

![Een zomernacht: de voorspelling om 21:00, het bericht om te openen om 22:15, dat om te sluiten om 7:00](../images/nl/soiree.svg)

De berichten komen alleen als luchten nuttig is.

- **Avondvoorspelling**: geeft de twee tijden vooraf. Je kiest wanneer je die ontvangt, tussen 17:00 en 23:00. Moet je de ramen al eerder openen, dan krijg je de voorspelling 30 minuten voor dat moment.
- **Melding om de ramen te openen**: komt zodra het buiten echt koeler is.
- **Melding om de ramen te sluiten**: komt 30 minuten voordat je moet sluiten. Verdwijnt na 2 uur.

Voor de laatste twee kies je: uitgeschakeld, gewoon of dringend. Een **dringende** melding verschijnt zelfs in de focusmodus.

![Wat je wanneer ontvangt: de gewone meldingen zijn 's nachts uitgeschakeld, de dringende komen dan als gewone binnen](../images/nl/heures-notifications.svg)

Op de pagina Instellingen heeft elke soort een eigen schakelaar:

- **Aan** (oranje bel): je ontvangt de meldingen op elk moment.
- **Beperkt** (blauwe bel met een Z): ze zijn uitgeschakeld in de uren die eronder staan.

Standaard zijn beide beperkt van 23:00 tot 7:00. Voor de dringende meldingen zijn er nog twee instellingen:

- De knop “+” voegt een tweede periode toe, bijvoorbeeld tijdens het werk.
- **Vervangen door gewone meldingen**: standaard aan. In die uren krijg je toch bericht, maar als gewone melding. Staat dit uit, dan krijg je niets.

## 4. De kamers beschrijven

Ga naar **Instellingen, Apparaten & diensten, In de koelte**. Kies **Kamer toevoegen**, één keer per kamer.

| Vraag | Wat vul je in? |
|---|---|
| Naam van de kamer | De naam die je zelf gebruikt: “Woonkamer”, “Slaapkamer” |
| Thermometer | In de schaduw, ver van een raam, een radiator en een apparaat dat warmte geeft |
| Ruimte in Home Assistant | Laat leeg: de integratie neemt de ruimte met dezelfde naam, of anders die van de thermometer |
| Vloeroppervlak | In m² |
| Bouwwijze | Zie hieronder |

### De bouwwijze kiezen

De bouwwijze bepaalt of de kamer warmte of koelte lang vasthoudt. Kijk naar het materiaal dat in contact komt met de lucht in de kamer.

| Keuze | Jouw kamer |
|---|---|
| Licht | Houtskeletbouw, ingerichte zolder, overal gipsplaten, houten vloer op balken |
| Gemiddeld | Muren met isolatie aan de binnenkant, tegelvloer |
| Zwaar | Muren van natuursteen, baksteen of beton zonder isolatie aan de binnenkant, dikke betonvloer |

Twijfel je? Kies “Gemiddeld”.

## 5. Elk raam beschrijven

![De ruiten meten zonder kozijn, daarna binnen voor het raam de oriëntatie aflezen op het kompas](../images/nl/mesurer-fenetre.svg)

### De ruit meten

Meet alleen het glas, zonder kozijn: breedte × hoogte, in meters. Tel de ruiten van hetzelfde raam bij elkaar op. Een ruit van 50 cm bij 120 cm is 0,5 × 1,2 = 0,6 m².

Heb je alleen de afmetingen van het raam met kozijn, vermenigvuldig het oppervlak dan met 0,7.

### De oriëntatie vinden

Ga in de kamer voor het raam staan en kijk recht naar buiten. De richting die het kompas aangeeft, is de oriëntatie van het raam. Houd de telefoon uit de buurt van metaal en van het rolluik, want die verstoren de meting.

Heb je geen kompas, open dan een plattegrond van je straat met het noorden bovenaan. Kijk je vanuit het raam naar de onderkant van de kaart, dan ligt het raam op het zuiden.

Kies een van de 8 richtingen, of geef de graden op: noord 0, oost 90, zuid 180, west 270.

### In de gevel of in het dak

Kies “In het dak” voor een schuin raam. In de zomer krijgt het veel meer zon dan een raam in de gevel.

### Obstakel (optioneel)

- **Huis of bomen aan de overkant**: vul “Zon geblokkeerd onder” in.
- **Balkon of dakoverstek**: vul “Zon geblokkeerd boven” in.

Het obstakel geef je op in graden boven de horizon. Voorbeeld: aan de overkant staat op 10 m afstand een huis. Het dak steekt 4 m uit boven het midden van je raam. Dat huis houdt de zon tegen onder ongeveer 22°. Laat leeg als je het niet zeker weet.

### Dit rolluik aansturen

Vink dit vakje uit voor een rolluik dat de integratie nooit mag bewegen. Ze houdt toch rekening met de zon die door dit raam binnenkomt.

Eén rolluik kan meerdere ramen van een kamer bedekken. Geef ze allemaal op met dit rolluik: er komt maar één beslissing.

## 6. Enkele dagen observeren

In het begin staat **Echt aansturen** uit: er beweegt geen rolluik. Open **In de koelte** in de zijbalk.

![De pagina Instellingen: de status en de laatste beslissing, de hoofdinstellingen, dan elke kamer](../images/nl/page-reglages.svg)

Controleer op een zonnige dag twee dingen:

- **Het rolluik zou dichtgaan vlak voordat de zon op het glas komt.** Is dat niet zo, corrigeer dan de oriëntatie.
- **Het verwachte maximum lijkt op de werkelijkheid**, met open rolluiken. Met meer metingen wordt het nauwkeuriger.

## 7. “Echt aansturen” aanzetten

1. Schakel de automatiseringen uit die deze rolluiken al sluiten vanwege de zon.
2. Zet **Echt aansturen** aan, op een dag dat je thuis bent.

Je kunt een rolluik altijd zelf bedienen. De integratie laat het dan 2 uur of langer met rust.

## 8. Ochtend, avond en afwezigheid (optioneel)

Deze functies vind je op de pagina Instellingen. Standaard staan ze uit. Ze gelden voor de rolluiken die de integratie aanstuurt, ingedeeld in zones. Zolang **Echt aansturen** uitstaat, werken ze in simulatie.

| Schakelaar | Wat hij doet |
|---|---|
| **Ochtendopening** | Opent de rolluiken op de gekozen tijd, nooit vóór zonsopgang |
| **Opnieuw sluiten bij te veel zon** | Een rolluik dat je 's ochtends met de hand opent, gaat na 20 minuten één keer weer dicht als de zon te veel verwarmt. Open je het opnieuw, dan blijft het open |
| **Avondsluiting** | Sluit één keer per avond. Je stelt in hoelang **vóór** of **na** zonsondergang |
| **Alleen als er niemand is geweest** | Sluit 's avonds alleen als sinds 4:00 niemand thuis een rolluik heeft bediend en er geen gevolgde persoon thuis was |
| **Ik ben afwezig** | Houdt de rolluiken van de afwezigheidszone dicht tot je terug bent. **Stoppen op een datum**: de afwezigheid stopt vanzelf op de gekozen dag en tijd |

- Een rolluik dat je 's ochtends zelf hebt bediend, gaat die ochtend niet vanzelf open. Dreigt de zon de kamer te veel op te warmen, dan gaat het rolluik pas open als de zon weg is.
- **Terrasdeuren:** moet een rolluik open blijven als je naar buiten gaat? Vink dan **Dit rolluik aansturen** uit. De integratie sluit het dan nooit.
- Een gesloten rolluik laat minder lucht door: denk eraan op de avonden dat je lucht.

| Zone | Rolluiken |
|---|---|
| **Woonzone** | Gaan 's ochtends open op de tijd van de woonzone en gaan 's avonds dicht |
| **Slaapzone** | Gaan 's ochtends open op hun eigen tijd en gaan 's avonds dicht |
| **Afwezigheidszone** | Zijn dicht zolang je afwezig bent. De andere rolluiken gaan gewoon door |

In het begin staan de rolluiken van kamers met “slaapkamer” in de naam in de slaapzone, de andere in de woonzone, en alle in de afwezigheidszone. Om de zones te wijzigen of de te volgen personen te kiezen: **Configureren**, **Rolluikzones en afwezigheid**. Heb je personen gekozen, dan tel je als afwezig zodra er 30 minuten lang niemand van hen thuis is.

Stuurt Dooi je rolluiken al aan, laat deze schakelaars dan uit.

## Dagelijks gebruik

![De pagina Luchten: de volgende periode om te openen, dan de details per kamer](../images/nl/page-aeration.svg)

Lucht wanneer het je uitkomt. Doe je de ramen niet open, dan blijven de rolluiken het huis net zo goed beschermen.

### Te donker of te warm

- **Sluit een rolluik te vaak?** Verhoog de temperatuur met een graad, of kies **Licht**.
- **Blijft het huis te warm?** Verlaag de temperatuur, of kies **Koelte**.

### Alle instellingen

| Instelling | Effect |
|---|---|
| **Zonbescherming** | Sluit en opent de rolluiken volgens het zonnebudget |
| **Prioriteit** | **Licht**: sluit minder en laat 1 °C boven je limiet toe. **Evenwicht**: de standaardkeuze. **Koelte**: mikt op 1 °C onder je limiet |
| **Advies om te luchten** | Zet alle meldingen over luchten uit of weer aan |
| **Op hitte anticiperen** | Kijkt 7 dagen vooruit in plaats van 48 uur, zodat je al lucht in de nachten vóór de hitte |
| **Tijd van de voorspelling** | Standaard 21:00 |
| **Nachtisolatie** | Sluit bij koud weer 's avonds en opent 's ochtends weer. Standaard uit |
| **Niet openen vóór** | Vóór deze tijd gaat 's ochtends geen rolluik open |
| **Slaapkamers niet openen vóór** | Hetzelfde, voor de slaapkamers. Standaard 9:00 |

## Bij problemen

- **Een rolluik beweegt niet.** Lees de reden die bij de kamer staat en controleer of **Echt aansturen** aanstaat. Heb je het rolluik zelf bediend, dan laat de integratie het 2 uur of langer met rust.
- **Een reparatie meldt een rolluik.** Het heeft de gevraagde stand niet bereikt na twee pogingen. Bedien het vanuit Home Assistant om de motor en de verbinding te controleren.
- **Een reparatie meldt het weer.** Er komen al 3 uur geen voorspellingen binnen. Controleer de weerdienst. Zonder voorspellingen gaat er geen nieuw rolluik dicht.
- **Er gaat niets dicht terwijl het buiten aangenaam is en binnen warm.** Zie [Bij koud weer](HOW_IT_WORKS.md#bij-koud-weer).
