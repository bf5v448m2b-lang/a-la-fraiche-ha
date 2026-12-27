# Journal des versions

## 0.3.0 (bêta)

- **Une page dans le bandeau**, facultative : l'aération d'abord, puis les réglages.
- **Une seule température à ne pas dépasser** pour toute la maison.
- Les notifications d'aération arrivent aussi dans Home Assistant, et s'effacent partout une fois leur période passée.
- **Notifications** : une prévision le soir, puis une notification au moment d'ouvrir et de refermer, standard ou urgente. Vous choisissez les heures où les désactiver.
- **Redoux** contient déjà la protection contre la chaleur : l'assistant prévient s'il est installé.
- **Anticiper les fortes chaleurs** : l'aération regarde 7 jours devant, et commence dès les nuits qui précèdent la chaleur si la maison garde cette fraîcheur. Désactivable.
- Thermomètre extérieur muet : la météo le remplace, aussi sur la page.
- Le journal est remplacé par la dernière décision.
- Chaque pièce est rangée d'office dans la bonne pièce de Home Assistant : celle choisie dans Redoux, sinon celle du même nom, sinon celle du thermomètre.

## 0.2.0 (bêta)

- L'intégration s'appelle maintenant **À la fraîche** (avant : « Protection thermique »), avec une nouvelle icône.
- L'identifiant technique et l'adresse du dépôt changent aussi. Si vous aviez installé la 0.1.0, supprimez-la, puis installez « À la fraîche » et refaites l'assistant.
- Aucun changement dans les décisions ni dans les réglages.

## 0.1.0 (bêta)

Première version.

- Prévision de la température de chaque pièce sur 48 heures, avec le soleil reçu par chaque fenêtre.
- Fermeture des volets nécessaires pour rester sous la limite, avant l'arrivée du soleil, puis réouverture.
- Aucune saison à régler.
- Apprentissage de chaque pièce.
- Conseils d'aération, sauf quand la climatisation tourne ou vient de tourner.
- Isolation de nuit, facultative.
- Reprise des pièces et des fenêtres déjà déclarées dans Redoux.
- Simulation au départ : aucun volet ne bouge.

Version bêta : elle n'a pas encore passé un été complet en pilotage réel.
