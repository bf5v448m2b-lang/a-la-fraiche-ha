# Anleitung

Sommerfrische schließt deine Rollläden, bevor die Sonne das Haus zu stark aufheizt. Sie sagt dir auch, wann du die Fenster öffnen sollst, um es abzukühlen.

![Die fünf Schritte: installieren, Fragen beantworten, Räume beschreiben, beobachten, den Echtbetrieb einschalten](../images/de/parcours.svg)

## 1. Bevor du anfängst

- **Probiere deine Rollläden aus.** Öffne und schließe jeden über Home Assistant. Sein Zustand muss sich auf dem Bildschirm ändern.
- **Nimm ein Maßband und den Kompass deines Handys.** Du brauchst sie, um die Fenster zu beschreiben.
- **Lass aus, was keinen Wind verträgt:** Markisen und Raffstores (Außenjalousien).

Heizt Tauwetter schon dein Haus? Installiere Sommerfrische nicht: Tauwetter enthält denselben Schutz. Der Assistent erinnert dich daran und sagt dir, wo du ihn findest.

## 2. Fragen des Assistenten: das Haus

| Frage | Was du antworten sollst |
|---|---|
| Wetterdienst | Ein Wetterdienst mit **stündlichen** Vorhersagen. Der Assistent prüft das |
| Maximale Raumtemperatur | Für das ganze Haus gleich: anfangs 25 °C |
| Außenthermometer | Optional. Im Schatten, sonst zeigt es zu warm an. Liefert es keine Werte mehr, springt der Wetterdienst ein |
| Wolkensensor | Optional. Ohne ihn genügt der Wetterdienst |
| Klimageräte | Werden angeboten, falls vorhanden. Nach ihrem Betrieb wird 12 Stunden lang kein Öffnen empfohlen |
| Seite in der Seitenleiste anzeigen | Lass den Haken gesetzt: Das ganze Haus ist dort zusammengefasst |

## 3. Fragen des Assistenten: die Benachrichtigungen

![Eine Sommernacht: die Vorhersage um 21:00, die Meldung zum Öffnen um 22:15, die zum Schließen um 7:00](../images/de/soiree.svg)

Die Meldungen kommen nur, wenn Lüften sinnvoll ist.

- **Abendvorhersage**: Sie nennt dir die beiden Uhrzeiten im Voraus. Du wählst, wann du sie erhältst, zwischen 17:00 und 23:00. Muss früher geöffnet werden, kommt sie 30 Minuten vor dem Öffnen.
- **Benachrichtigung zum Öffnen der Fenster**: Sie kommt, wenn es draußen wirklich kühler ist.
- **Benachrichtigung zum Schließen der Fenster**: Sie kommt 30 Minuten vor der Zeit. Sie verschwindet nach 2 Stunden.

Bei den letzten beiden hast du die Wahl: deaktiviert, normal oder dringend. Eine **dringende** Benachrichtigung erscheint auch im Fokus-Modus.

![Je nach Uhrzeit: Die normalen sind nachts deaktiviert, die dringenden kommen dann als normale](../images/de/heures-notifications.svg)

Auf der Seite Einstellungen hat jede Art ihren eigenen Schalter:

- **An** (orange Glocke): Du erhältst die Benachrichtigungen zu jeder Zeit.
- **Eingeschränkt** (blaue Glocke mit einem Z): Sie sind zu den darunter angezeigten Uhrzeiten deaktiviert.

Anfangs sind beide von 23:00 bis 7:00 eingeschränkt. Für die dringenden gibt es zwei weitere Einstellungen:

- Mit „+“ fügst du einen zweiten Zeitraum hinzu, zum Beispiel für die Arbeitszeit.
- **Durch normale ersetzen**: anfangs eingeschaltet. In diesen Stunden wirst du trotzdem benachrichtigt, nur nicht dringend. Ist es ausgeschaltet, erhältst du nichts.

## 4. Die Räume beschreiben

Gehe zu **Einstellungen, Geräte & Dienste, Sommerfrische**. Wähle **Raum hinzufügen**, einmal pro Raum.

| Frage | Was du antworten sollst |
|---|---|
| Name des Raums | Den, den du selbst benutzt: „Wohnzimmer“, „Schlafzimmer“ |
| Thermometer | Im Schatten, fern von Scheibe, Heizkörper und Geräten, die Wärme abgeben |
| Bereich in Home Assistant | Leer lassen: Der gleichnamige wird genommen, sonst der des Thermometers |
| Grundfläche | In m² |
| Bauweise | Siehe unten |

### Die Bauweise wählen

Von der Bauweise hängt ab, wie lange der Raum Wärme oder Kühle hält. Schau, welche Materialien mit der Raumluft in Berührung kommen.

| Auswahl | Dein Raum |
|---|---|
| Leicht | Holzständerbau, ausgebautes Dachgeschoss, überall Gipskarton, Parkett auf Holzbalken |
| Mittel | Innen gedämmte Wände, Fliesenboden |
| Schwer | Wände aus Stein, Ziegel oder Beton ohne Innendämmung, dicker Betonboden |

Unsicher? Nimm „Mittel“.

## 5. Jedes Fenster beschreiben

![Die Scheiben ohne Rahmen messen, dann die Ausrichtung am Kompass ablesen, vor der Scheibe stehend](../images/de/mesurer-fenetre.svg)

### Die Scheibe messen

Miss nur das Glas, ohne Rahmen: Breite × Höhe, in Metern. Addiere die Scheiben desselben Fensters. Eine Scheibe von 50 cm mal 120 cm ergibt 0,5 × 1,2 = 0,6 m².

Hast du nur die Maße des Fensters mit Rahmen, multipliziere seine Fläche mit 0,7.

### Die Ausrichtung finden

Stell dich im Raum vor das Fenster und schau geradeaus nach draußen. Die Richtung, die der Kompass anzeigt, ist die Ausrichtung des Fensters. Halte das Handy fern von Metall und vom Rollladen, sie verfälschen die Messung.

Ohne Kompass: Öffne eine Karte deiner Straße, mit Norden oben. Ein Fenster, das zum unteren Rand der Karte zeigt, schaut nach Süden.

Wähle eine der 8 Richtungen oder gib die Grad an: Norden 0, Osten 90, Süden 180, Westen 270.

### In der Fassade oder im Dach

Wähle „Im Dach“ für ein geneigtes Fenster. Im Sommer bekommt es deutlich mehr Sonne als ein Fenster in der Fassade.

### Hindernis (optional)

- **Haus oder Bäume gegenüber**: Fülle „Sonne verdeckt unterhalb von“ aus.
- **Balkon oder Dachüberstand**: Fülle „Sonne verdeckt oberhalb von“ aus.

Das Hindernis wird in Grad über dem Horizont angegeben. Ragt das Dach des Hauses gegenüber in 10 m Entfernung 4 m über die Mitte deines Fensters hinaus, verdeckt es die Sonne unterhalb von etwa 22°. Lass es leer, wenn du unsicher bist.

### Diesen Rollladen steuern

Entferne diesen Haken bei einem Rollladen, den die Integration nie bewegen soll. Die Sonne, die durch dieses Fenster kommt, berücksichtigt sie trotzdem.

Ein Rollladen kann mehrere Fenster eines Raums abdecken. Gib sie alle mit diesem Rollladen an: Es gibt dann nur eine Entscheidung.

## 6. Ein paar Tage beobachten

Anfangs ist **Echtbetrieb** ausgeschaltet: Kein Rollladen bewegt sich. Öffne **Sommerfrische** in der Seitenleiste.

![Die Seite Einstellungen: der Status und die letzte Entscheidung, die Haupteinstellungen, dann jeder Raum](../images/de/page-reglages.svg)

Prüfe an einem sonnigen Tag zwei Dinge:

- **Der Rollladen würde schließen, kurz bevor die Sonne auf die Scheibe trifft.** Sonst korrigiere die Ausrichtung.
- **Das vorhergesagte Maximum passt zur Wirklichkeit**, bei offenen Rollläden. Mit den Messungen wird es genauer.

## 7. Den Echtbetrieb einschalten

1. Deaktiviere die Automatisierungen, die diese Rollläden schon wegen der Sonne schließen.
2. Schalte **Echtbetrieb** ein, an einem Tag, an dem du zu Hause bist.

Du kannst einen Rollladen jederzeit selbst bewegen. Er wird dann 2 Stunden oder länger in Ruhe gelassen.

## 8. Morgen, Abend und Abwesenheit (optional)

Diese Funktionen stehen auf der Seite Einstellungen und sind anfangs ausgeschaltet. Sie gelten für die gesteuerten Rollläden, die in Gruppen eingeteilt sind. Solange **Echtbetrieb** ausgeschaltet ist, laufen sie nur als Simulation.

| Schalter | Was er tut |
|---|---|
| **Morgens öffnen** | Öffnet die Rollläden zur gewählten Uhrzeit, nie vor Sonnenaufgang |
| **Bei zu viel Sonne wieder schließen** | Ein morgens von Hand geöffneter Rollladen wird nach 20 Minuten einmal wieder geschlossen, wenn die Sonne zu stark heizt. Öffnest du ihn erneut, bleibt er offen |
| **Abends schließen** | Schließt einmal pro Abend. Der Abstand zum Sonnenuntergang ist einstellbar, **davor** oder **danach** |
| **Nur wenn niemand da war** | Schließt abends nur, wenn seit 4:00 morgens kein Rollladen von Hand bedient wurde und keine der ausgewählten Personen da war |
| **Ich bin abwesend** | Hält die Rollläden der Abwesenheitsgruppe bis zu deiner Rückkehr geschlossen. **Zu einem festen Datum beenden**: Die Abwesenheit endet von selbst am gewählten Tag zur gewählten Uhrzeit |

- Ein Rollladen, den du morgens bewegt hast, wird nicht automatisch geöffnet. Ein Rollladen, der wegen der Sonne gleich wieder schließen müsste, öffnet sich erst, wenn sie am Fenster vorbei ist.
- **Terrassentüren:** Soll ein Rollladen offen bleiben, wenn du hinausgehst, entferne bei ihm den Haken **Diesen Rollladen steuern**. Er wird dann nie geschlossen.
- Ein geschlossener Rollladen lässt weniger Luft durch: Denk daran an Abenden, an denen du lüftest.

| Gruppe | Ihre Rollläden |
|---|---|
| **Wohnbereich** | Öffnen sich morgens zur Uhrzeit des Wohnbereichs, schließen sich abends |
| **Schlafbereich** | Öffnen sich zu ihrer eigenen Uhrzeit, schließen sich abends |
| **Abwesenheitsgruppe** | Bleiben während der ganzen Abwesenheit geschlossen. Die anderen laufen wie gewohnt weiter |

Anfangs gehören die Rollläden der Räume mit „Schlafzimmer“ im Namen zum Schlafbereich, die anderen zum Wohnbereich und alle zur Abwesenheitsgruppe. Gruppen und Personen änderst du unter **Konfigurieren**, **Rollladengruppen und Abwesenheit**. Sind Personen ausgewählt, giltst du als abwesend, wenn seit 30 Minuten keine davon zu Hause ist.

Steuert Tauwetter schon deine Rollläden, lass diese Schalter ausgeschaltet.

## Im Alltag

![Die Seite Lüften: der nächste Zeitraum zum Öffnen, dann die Details zu jedem Raum](../images/de/page-aeration.svg)

Lüfte, wenn du kannst. Öffnest du nicht, bleibt der Schutz durch die Rollläden derselbe.

### Zu dunkel oder zu warm

- **Ein Rollladen schließt zu oft?** Erhöhe die maximale Raumtemperatur um ein Grad oder wähle **Licht**.
- **Das Haus bleibt zu warm?** Senke sie oder wähle **Kühle**.

### Alle Einstellungen

| Einstellung | Wirkung |
|---|---|
| **Sonnenschutz** | Schließt und öffnet die Rollläden nach dem Sonnenbudget |
| **Priorität** | **Licht**: schließt seltener und lässt 1 °C mehr als deine Grenze zu. **Ausgewogen**: die Voreinstellung. **Kühle**: senkt deine Grenze um 1 °C |
| **Lüftungsempfehlungen** | Schaltet alle Benachrichtigungen zum Lüften aus oder wieder ein |
| **Schon vor der Hitze lüften** | Nutzt die Vorhersagen für 7 Tage statt für 48 Stunden, damit du schon in den Nächten vor der Hitze lüftest |
| **Uhrzeit der Vorhersage** | Anfangs 21:00 |
| **Kälteschutz in der Nacht** | Schließt bei kaltem Wetter abends und öffnet morgens wieder. Anfangs ausgeschaltet |
| **Früheste Öffnungszeit** | Die Uhrzeit, vor der morgens kein Rollladen geöffnet wird |
| **Früheste Öffnungszeit der Schlafzimmer** | Dasselbe für die Schlafzimmer. Anfangs 9:00 |

## Bei Problemen

- **Ein Rollladen bewegt sich nicht.** Lies den Grund, den der Raum anzeigt, und prüfe dann, ob **Echtbetrieb** eingeschaltet ist. Hast du ihn selbst bewegt, wird er 2 Stunden oder länger in Ruhe gelassen.
- **Eine Reparatur meldet einen Rollladen.** Er hat den verlangten Zustand nach zwei Versuchen nicht erreicht. Steuere ihn über Home Assistant, um Motor und Verbindung zu prüfen.
- **Eine Reparatur meldet den Wetterdienst.** Die Vorhersagen fehlen seit 3 Stunden. Prüfe den Wetterdienst. Ohne Vorhersagen werden keine weiteren Rollläden geschlossen.
- **Nichts schließt sich, obwohl es draußen mild und drinnen warm ist.** Siehe [Bei kaltem Wetter](HOW_IT_WORKS.md#bei-kaltem-wetter).
