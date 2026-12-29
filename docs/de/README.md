# Sommerfrische (À la fraîche) für Home Assistant: Rollläden gegen Hitze und der richtige Moment zum Lüften

[English](../../README.md) · [Français](../../README.fr.md) · **Deutsch** · [Nederlands](../nl/README.md) · [Italiano](../it/README.md) · [Español](../es/README.md) · [Polski](../pl/README.md)

<img src="../../custom_components/a_la_fraiche/brand/icon.png" width="128" alt="Symbol: tagsüber geschlossene Rollläden, nachts offenes Fenster">

**Deine Rollläden lassen die Sonne herein, wenn es sinnvoll ist, und halten sie draußen, wenn der Raum zu warm wird.**

Die Integration sagt die Temperatur jedes Raums für 48 Stunden voraus: Wetter, Sonne auf jedem Fenster, bereits gespeicherte Wärme. Unter deiner Grenze bleiben die Rollläden offen. Wird die Grenze voraussichtlich überschritten, schließt sie die nötigen Rollläden, bevor die Sonne kommt. Sie öffnet sie wieder, wenn die Sonne vorbei ist.

![Das Sonnenbudget: Bei offenen Rollläden überschreitet der Raum die Grenze, sind die nötigen Rollläden geschlossen, bleibt er darunter](../images/de/budget-soleil.svg)

- **Keine Jahreszeit einzustellen.** Bei kaltem Wetter kommt die Sonne immer herein.
- **Deine Handgriffe haben Vorrang.** Ein Rollladen, den du selbst bewegst, wird mindestens 2 Stunden lang in Ruhe gelassen.
- **Morgen, Abend, Abwesenheit**, ganz nach Wunsch: zu deiner Uhrzeit öffnen, nach Sonnenuntergang schließen, bei Abwesenheit geschlossen halten.
- **Jede Entscheidung wird erklärt**, in deiner Sprache, mit der vorhergesagten Temperatur.
- **Lüften von wann bis wann.** Wenn es sich lohnt, sagt dir eine Vorhersage abends zur gewählten Uhrzeit, wann du öffnen und wann du wieder schließen sollst. Danach bekommst du zum richtigen Zeitpunkt eine Benachrichtigung, anhand der Messungen. Der Sonnenschutz verlässt sich nie darauf, dass du lüftest.

## Was du brauchst

- Home Assistant 2026.12 oder neuer.
- Motorisierte Rollläden oder Klappläden, die in Home Assistant sichtbar sind.
- Ein Wetterdienst mit stündlichen Vorhersagen.
- Möglichst ein Thermometer pro Raum.
- Die Glasfläche und die Ausrichtung deiner Fenster: [Die Anleitung](GUIDE.md) zeigt, wie du sie findest.

## Installieren

[![Dieses Repository im Marketplace deines Home Assistant öffnen](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=bf5v448m2b-lang&repository=a-la-fraiche-ha&category=integration)

1. Füge unter **Einstellungen, Marketplace** das Repository über einen Link hinzu: `https://github.com/bf5v448m2b-lang/a-la-fraiche-ha`.
2. Installiere „Cool Spell (À la fraîche)“ und starte neu, wenn Home Assistant es verlangt.
3. Füge die Integration unter **Einstellungen, Geräte & Dienste** hinzu.

Heizt [Tauwetter](https://github.com/bf5v448m2b-lang/redoux-ha) schon dein Haus? Installiere Sommerfrische nicht zusätzlich: Tauwetter enthält denselben Schutz.

## Die ersten Tage: Simulation

Am Anfang bewegt sich kein Rollladen. Die Seite **Sommerfrische** in der Seitenleiste zeigt für jeden Raum, was die Integration tun würde. Wenn die Entscheidungen für dich passen, schalte **Echtbetrieb** ein.

## Grenzen

- **Rollläden nur offen oder geschlossen.** Keine Zwischenstellung, wegen des Windes.
- **Markisen, Raffstores (Außenjalousien) und alles, was keinen Wind verträgt, sind ausgeschlossen.** Die Integration überwacht den Wind nicht.
- Sie verringert die Wärme, die hereinkommt. Während einer langen Hitzewelle kann die Grenze trotz geschlossener Rollläden überschritten werden.
- Beta-Version: Sie hat noch keinen ganzen Sommer im Echtbetrieb erlebt.

## Häufige Fragen

**Wie schließe ich meine Rollläden bei Hitze automatisch?**
Beschreibe deine Fenster im Assistenten. Die Integration berechnet, wann die Sonne auf jede Scheibe trifft. Sie schließt vorher, aber nur, wenn der Raum deine Grenze überschreiten würde.

**Was ist der Unterschied zu einer Automatisierung nach Sonnenstand?**
Eine Automatisierung schließt, sobald die Sonne auf die Fassade scheint. Hier entscheidet die vorhergesagte Raumtemperatur: An einem milden Tag kommt das Licht herein.

**Wann soll ich nachts die Fenster öffnen, um das Haus zu kühlen?**
Eine Meldung nennt dir die Zeit zum Öffnen und die Zeit zum Schließen, geprüft mit deinen Thermometern.

**Brauche ich ein Konto oder einen Onlinedienst?**
Nein. Alles wird bei dir zu Hause berechnet, in Home Assistant.

## Dokumentation

- [Die bebilderte Anleitung](GUIDE.md): installieren, Benachrichtigungen einstellen, Fenster beschreiben, die Seiten nutzen.
- [Die Funktionsweise](HOW_IT_WORKS.md): wie die Entscheidungen getroffen werden.
- [Das Änderungsprotokoll](../../CHANGELOG.md).

## Lizenz

[MIT](../../LICENSE): Du darfst die Integration frei verwenden, ändern und weitergeben. Sie wird ohne Gewähr bereitgestellt.
