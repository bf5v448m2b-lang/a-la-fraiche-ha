# Wie die Entscheidungen getroffen werden

## Das Sonnenbudget

Ein Raum kann eine bestimmte Menge Sonne aufnehmen, bevor er deine Grenze überschreitet. Das ist sein Budget. Es ist groß, wenn es kühl ist, und in einer Hitzewelle null.

![Das Sonnenbudget: Bei offenen Rollläden überschreitet der Raum die Grenze, sind die nötigen Rollläden geschlossen, bleibt er darunter](../images/de/budget-soleil.svg)

Bei jeder Berechnung geht die Integration so vor:

1. Sie sagt die Temperatur des Raums für 48 Stunden voraus, bei offenen Rollläden;
2. sie lässt die Sonne herein, wenn die Grenze eingehalten wird;
3. sonst schließt sie rechnerisch einen Rollladen nach dem anderen, beginnend mit dem, der pro Stunde Dunkelheit am meisten Wärme abhält;
4. sie hört auf, sobald die Grenze eingehalten wird oder weiteres Schließen kaum etwas bringt.

Die Vorausschau auf zwei Tage ist wichtig. Die heute gespeicherte Wärme ist morgen noch da: Am Vortag einer Hitzewelle schließt die Integration früher, als es für den laufenden Tag allein nötig wäre.

## Was in die Vorhersage einfließt

- **Die Sonne**: ihre für deinen Standort berechnete Position, die Ausrichtung des Fensters, seine Fläche, seine Neigung, ein eventuelles Hindernis.
- **Die Wolken**: der vorhergesagte Prozentwert. Liefert dein Wetterdienst ihn nicht, wird er aus dem angekündigten Wetter abgeleitet.
- **Die Scheibe**: Eine übliche Doppelverglasung lässt etwa 60 % der Sonne durch. Bei geschlossenem Rollladen bleiben etwa 10 %.
- **Die Außenluft**: die Vorhersagen, für die ersten Stunden durch dein Außenthermometer korrigiert.
- **Der Raum**: seine aktuelle Temperatur und das, was die Integration über ihn gelernt hat.

### Deine Fenster gelten immer als geschlossen

Die Vorhersage gilt bei geschlossenen Fenstern. Niemand lüftet jede Nacht, die ganze Nacht und in jedem Raum: Der Schutz verlässt sich nie darauf.

Hast du gelüftet, zeigen es die Thermometer. Die Berechnung berücksichtigt das nach 5 Minuten, Raum für Raum, und die Sonne darf länger herein. Erwärmt sich der Raum danach, schließt sich der Rollladen.

## Bei kaltem Wetter

Liegt die vorhergesagte Außentemperatur im Mittel über 48 Stunden unter 12 °C, schließt sich wegen der Sonne kein Rollladen. Jeder Sonnenstrahl spart Heizenergie.

Diese Regel kennt keine Ausnahme. Ein Raum mit großen Fenstern kann an einem kalten, sonnigen Tag also seine Grenze überschreiten. Öffne ein paar Minuten ein Fenster oder schließe den Rollladen selbst: Dein Handgriff wird respektiert.

## Wenn starke Hitze angekündigt ist

Der Schutz senkt die Grenze um 1 °C, wenn für die nächsten drei Tage starke Hitze vorhergesagt ist: ein Tag mit 30 °C oder zwei Tage mit 25 °C, denen Nächte mit 16 °C oder mehr folgen. Mit der Priorität **Kühle** ist das schon so: Es ändert sich nichts.

## Wenn sich ein Rollladen bewegt

Die Integration rechnet alle 5 Minuten und bei jeder Bewegung eines Rollladens neu.

| Situation | Entscheidung |
|---|---|
| Der Plan verlangt das Schließen | Schließen 30 Minuten, bevor die Sonne kommt |
| Die Sonne hat das Fenster verlassen | Wieder öffnen |
| Das Schließen ist nicht mehr nötig, obwohl die Sonne noch da ist | Wieder öffnen, wenn die Berechnung das 60 Minuten lang bestätigt und noch mindestens 60 Minuten Sonne bleiben |
| Die Sonne ist untergegangen | Kein Öffnen vor dem Morgen. Es gilt die **Früheste Öffnungszeit** |
| Du bewegst einen Rollladen | Er wird 2 Stunden lang in Ruhe gelassen |
| Du öffnest einen Rollladen wieder, der den Raum geschützt hat | Er bleibt offen, bis die Sonne am Fenster vorbei ist |

Ist **Morgens öffnen** ausgeschaltet, öffnet die Integration nur die Rollläden wieder, die sie selbst geschlossen hat. Schließt du oder ein anderes System einen, bleibt er geschlossen.

Zur Schonung der Motoren wartet ein Rollladen 20 Minuten zwischen zwei Bewegungen und bewegt sich auf Befehl der Integration höchstens 6 Mal pro Tag.

## Wenn eine Information fehlt

| Was fehlt | Was die Integration tut |
|---|---|
| Das Thermometer eines Raums: Es liefert nichts mehr oder zeigt seit 6 Stunden denselben Wert | Sie nimmt die letzte Messung, die weniger als 24 Stunden alt ist, sonst den Mittelwert der anderen Räume, sonst eine Schätzung nach der Wettervorhersage. Der angezeigte Grund nennt es |
| Die Vorhersagen | Die zuletzt empfangenen gelten 6 Stunden. Danach werden keine weiteren Rollläden geschlossen. Nach 3 Stunden erscheint eine Reparatur |
| Ein Rollladen, der nicht verfügbar oder gerade in Bewegung ist | Sie wartet |
| Ein Rollladen, der nicht innerhalb von 3 Minuten reagiert | Ein einziger weiterer Versuch, dann eine Reparatur |

## Was die Integration lernt

Anfangs schätzt sie jeden Raum nach seiner Grundfläche und seiner Bauweise. Danach vergleicht sie alle drei Stunden die gemessene Temperatur mit ihrer Vorhersage. Sie korrigiert drei Werte:

- wie schnell der Raum der Außentemperatur folgt;
- die Erwärmung durch die hereinkommende Sonne;
- die Wärme von Bewohnern und Geräten.

Das braucht einige Wochen mildes oder warmes Wetter. Die ältesten Messungen zählen immer weniger.

Änderst du ein Fenster, die Grundfläche des Raums oder seine Bauweise, beginnt das Lernen für diesen Raum von vorn.

## Was sie nicht lernt

- **Nichts, wenn geheizt werden kann.** Liegt der Außenmittelwert über 24 Stunden unter 14 °C, werden die Messungen verworfen.
- **Offene Fenster.** Messungen, die gemacht wurden, als Lüften empfohlen war, werden verworfen, ebenso jede Abweichung, die zu weit von der Vorhersage liegt. Ein nur wenig geöffnetes Fenster kann unbemerkt bleiben.
- **Deine Gewohnheiten.** Sie errät weder deine Zeiten noch deine Vorlieben. Die Grenze und die Priorität bleiben deine Wahl.
- **Deine Angaben.** Eine falsche Fläche oder Ausrichtung wird nicht korrigiert. Anhand der Uhrzeit, zu der die Sonne auf die Scheibe trifft, kannst du sie prüfen.
- **Die Klimaanlage.** Gib deine Klimageräte unter **Konfigurieren** an: Messungen, die gemacht wurden, als sie liefen, werden verworfen.

## Zum richtigen Zeitpunkt lüften

Geschlossene Rollläden halten die Wärme draußen. Um die Wärme loszuwerden, die schon hereingekommen ist, musst du die Fenster öffnen, wenn die Außenluft kühler ist.

Die Integration rät zum Öffnen, wenn zwei Bedingungen erfüllt sind: Der Raum ist warm oder wird es, und draußen ist es mindestens 2 °C kühler. Sie rät zum Schließen, wenn die Außenluft fast so warm wird wie der Raum.

### Nachts lüften

Die Integration berechnet einen Zeitraum für das ganze Haus: von der Uhrzeit, ab der die Außenluft einen ersten Raum abkühlt, bis zu der, ab der sie ihn aufwärmen würde.

1. **Die Vorhersage, abends um 21:00** (einstellbar von 17:00 bis 23:00), nennt die Uhrzeit zum Öffnen und die zum Schließen, auch mitten in der Nacht. Sie sagt auch, wie viel es bringt, schon vor dem Schlafengehen zu öffnen, und wie viel du verlierst, wenn du erst um 7:00 schließt. Bleibt die Nacht zu warm, rät sie, die Fenster geschlossen zu lassen.
2. **Die Meldung zum Öffnen** kommt nach einer Prüfung: Zwei Messungen im Abstand von 10 Minuten müssen draußen mindestens 2 °C weniger zeigen. Ohne Außenthermometer dient der Wetterdienst als Messwert, und es müssen 3 °C sein.
3. **Die Meldung zum Schließen** kommt 30 Minuten vor dem Ende, früher, wenn sich die Luft schneller erwärmt als vorhergesagt.

Du wählst die Uhrzeiten, zu denen diese Benachrichtigungen deaktiviert sind. Ist es eine Stunde nach der geplanten Zeit noch zu früh, sagt dir eine Meldung „Noch nicht“. Ein Zeitraum, der vor der Vorhersage beginnt, wird 30 Minuten vorher angekündigt. Ändert sich eine Uhrzeit in der Stunde nach der Vorhersage um mindestens 30 Minuten, erhältst du eine einzige Korrektur.

Ein Raum, den du vier empfohlene Nächte in Folge nicht lüftest, legt die Uhrzeiten nicht mehr fest und wird nicht mehr genannt. Er kommt zurück, sobald seine Messungen ein Lüften zeigen.

### Schon vor der Hitze lüften

Für das Lüften nutzt die Integration die Vorhersagen für 7 Tage, falls dein Wetterdienst sie liefert. Wird ein Raum erst in einigen Tagen deine Grenze überschreiten, berechnet sie, wie viel von der Kühle dieser Nacht dann noch übrig ist. Sind es mindestens 0,5 °C, rät sie, schon jetzt zu lüften, und nennt den Grund.

Ein Haus in schwerer Bauweise kannst du mehrere Nächte im Voraus lüften. In leichter Bauweise wäre die Kühle bis dahin verloren: Die Seite kündigt die Hitze an und sagt, dass es noch zu früh ist.

Ist **Schon vor der Hitze lüften** ausgeschaltet, zählen für das Lüften nur 48 Stunden, wie für die Rollläden.

**Klimaanlage.** Solange sie läuft und in den 12 Stunden danach wird kein Öffnen empfohlen. Hattest du Lüftungszeiten erhalten, sagt dir eine Meldung, die Fenster geschlossen zu lassen.

Angekündigter Regen, Gewitter und starker Wind werden gemeldet. Lärm und Einbruchsrisiko musst du selbst einschätzen.

## Morgen, Abend und Abwesenheit

Optionale Funktionen. Morgens und abends gelten sie für den Wohnbereich und den Schlafbereich. Die Abwesenheit hat Vorrang vor allem anderen. Danach kommt, was du selbst bewegst: Es bleibt 2 Stunden lang so.

| Funktion | Regel |
|---|---|
| Morgens | Einmal pro Tag, innerhalb von 2 Stunden nach der eingestellten Uhrzeit, wenn die Sonne aufgegangen ist. Nicht, wenn du diesen Rollladen seit 4:00 bewegt hast |
| Abends | Einmal pro Tag, innerhalb von 2 Stunden nach der Schließzeit. Ein für den Abend geschlossener Rollladen wird vor dem nächsten Tag nicht wieder geöffnet |
| Abwesenheit | Die Rollläden der Abwesenheitsgruppe schließen sich. Nach deiner Rückkehr öffnen sich die dabei geschlossenen wieder, tagsüber und nach der eingestellten Uhrzeit |

Bewegt Home Assistant einen Rollladen, zählt das nicht als Anwesenheit.

Eine Person mit unbekanntem Standort gilt als anwesend.

## Kälteschutz in der Nacht

Diese Funktion ist anfangs ausgeschaltet. Liegt die vorhergesagte Außentemperatur im Mittel unter 12 °C, schließt sie die Rollläden 30 Minuten nach Sonnenuntergang, um die Wärme im Haus zu halten. Sie öffnet sie bei Sonnenaufgang wieder, frühestens zu der Uhrzeit, die du eingestellt hast. Sie öffnet nur, was sie selbst geschlossen hat.

## Mit Tauwetter

Die beiden Integrationen melden sich ihre Befehle gegenseitig. Bewegt die eine einen Rollladen, hält die andere das nie für einen Handgriff von dir.

Ist **Echtbetrieb** hier eingeschaltet, schützt Tauwetter diese Rollläden nicht mehr vor der Sonne. Tauwetter steuert Morgen, Abend und Abwesenheit: Schalte diese Funktionen hier nicht ein.

## Was nicht dazugehört

- Markisen, Raffstores (Außenjalousien) und alles, was keinen Wind verträgt.
- Zwischenstellungen: Ein halb geschlossener Rollladen bietet dem Wind Angriffsfläche.
- Alltagsszenarien: Wecken, Kino, programmierter Urlaubsbeginn.
- Die Steuerung von Klimaanlage und Ventilatoren.
