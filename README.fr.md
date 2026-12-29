# À la fraîche pour Home Assistant : vos volets contre la chaleur, et l'heure d'aérer

[English](README.md) · **Français** · [Deutsch](docs/de/README.md) · [Nederlands](docs/nl/README.md) · [Italiano](docs/it/README.md) · [Español](docs/es/README.md) · [Polski](docs/pl/README.md)

<img src="custom_components/a_la_fraiche/brand/icon.png" width="128" alt="Icône : volets fermés le jour, fenêtre ouverte la nuit">

**Vos volets laissent entrer le soleil quand il est utile et le retiennent quand la pièce va avoir trop chaud.**

L'intégration prévoit la température de chaque pièce sur 48 heures : météo, soleil sur chaque fenêtre, chaleur déjà stockée. Sous votre limite, les volets restent ouverts. Si la limite va être dépassée, elle ferme les volets nécessaires, avant l'arrivée du soleil. Elle les rouvre quand il est passé.

![Le budget de soleil : volets ouverts la pièce dépasse la limite, volets choisis fermés elle reste dessous](docs/images/budget-soleil.svg)

- **Aucune saison à régler.** Par temps froid, le soleil entre toujours.
- **Vos gestes passent d'abord.** Un volet que vous touchez est laissé tranquille pendant 2 heures au moins.
- **Matin, soir, absence**, au choix : ouvrir à votre heure, fermer après le coucher du soleil, garder fermé quand vous êtes parti.
- **Chaque décision est expliquée**, dans votre langue, avec la température prévue.
- **Aérer de quand à quand.** Les soirs utiles, à l'heure choisie, une prévision donne l'heure d'ouvrir et de refermer. Des notifications préviennent ensuite au bon moment, mesures à l'appui. La protection n'y compte jamais.

## Ce qu'il vous faut

- Home Assistant 2026.12 ou plus récent.
- Des volets roulants ou battants motorisés, visibles dans Home Assistant.
- Une météo qui donne des prévisions heure par heure.
- Un thermomètre par pièce, de préférence.
- La surface des vitres et leur orientation : [le guide](docs/GUIDE.md) montre comment les trouver.

## Installer

[![Ouvrir ce dépôt dans le Marketplace de votre Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=bf5v448m2b-lang&repository=a-la-fraiche-ha&category=integration)

1. Dans **Paramètres, Marketplace**, ajoutez le dépôt depuis un lien : `https://github.com/bf5v448m2b-lang/a-la-fraiche-ha`.
2. Installez « Cool Spell (À la fraîche) », puis redémarrez si Home Assistant le demande.
3. Ajoutez-la dans **Paramètres, Appareils et services**.

[Redoux](https://github.com/bf5v448m2b-lang/redoux-ha) chauffe déjà votre maison ? N'installez pas À la fraîche en plus : Redoux contient la même protection.

## Les premiers jours : simulation

Au départ, aucun volet ne bouge. La page **À la fraîche**, dans le bandeau, montre pour chaque pièce ce que l'intégration ferait. Quand les décisions vous paraissent justes, allumez **Pilotage réel**.

## Limites

- **Volets ouverts ou fermés seulement.** Aucune position intermédiaire, à cause du vent.
- **Stores bannes, brise-soleil et tout ce qui craint le vent sont exclus.** L'intégration ne surveille pas le vent.
- Elle réduit la chaleur qui entre. Pendant une longue canicule, la limite peut être dépassée malgré les volets fermés.
- Version bêta : elle n'a pas encore passé un été complet en pilotage réel.

## Questions fréquentes

**Comment fermer mes volets automatiquement quand il fait chaud ?**
Décrivez vos fenêtres dans l'assistant. L'intégration calcule quand le soleil arrive sur chaque vitre. Elle ferme avant, seulement si la pièce doit dépasser votre limite.

**Quelle différence avec une automatisation qui suit le soleil ?**
Une automatisation ferme dès que le soleil touche la façade. Ici, la température prévue décide : un jour doux, la lumière entre.

**Quand ouvrir les fenêtres la nuit pour rafraîchir la maison ?**
Un message donne l'heure d'ouvrir et celle de refermer, vérifiées avec vos thermomètres.

**Faut-il un compte ou un service en ligne ?**
Non. Le calcul se fait chez vous, dans Home Assistant.

## Documentation

- [Le mode d'emploi illustré](docs/GUIDE.md) : installer, régler les notifications, décrire les fenêtres, utiliser les pages.
- [Le fonctionnement](docs/FONCTIONNEMENT.md) : comment les décisions sont prises.
- [Le journal des versions](CHANGELOG.fr.md).

## Licence

[MIT](LICENSE) : libre de l'utiliser, de la modifier et de la partager. Elle est fournie sans garantie.
