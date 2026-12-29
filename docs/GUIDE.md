# Mode d'emploi

À la fraîche ferme vos volets avant que le soleil ne chauffe trop la maison. Elle vous dit aussi quand ouvrir les fenêtres pour la rafraîchir.

![Les cinq étapes : installer, répondre à l'assistant, décrire les pièces, observer, allumer le pilotage réel](images/parcours.svg)

## 1. Avant de commencer

- **Essayez vos volets.** Ouvrez et fermez chacun depuis Home Assistant. Son état doit changer à l'écran.
- **Prenez un mètre et la boussole de votre téléphone.** Ils servent à décrire les fenêtres.
- **Écartez ce qui craint le vent** : stores bannes et brise-soleil.

Redoux chauffe déjà votre maison ? N'installez pas À la fraîche : Redoux contient la même protection. L'assistant vous le rappelle et vous dit où la trouver.

## 2. Répondre à l'assistant : la maison

| Question | Quoi répondre |
|---|---|
| Météo | Une météo qui donne des prévisions **heure par heure**. L'assistant la vérifie |
| Température maximale | La même pour toute la maison : 25 °C au départ |
| Thermomètre extérieur | Facultatif. À l'ombre, sinon il indique trop chaud. S'il ne répond plus, la météo le remplace |
| Capteur de nuages | Facultatif. Sans lui, la météo suffit |
| Climatiseurs | Proposés s'il y en a. Après leur marche, aucun conseil d'ouvrir pendant 12 heures |
| Page dans le bandeau latéral | Laissez coché : toute la maison y est résumée |

## 3. Répondre à l'assistant : les notifications

![Une nuit d'été : la prévision à 21 h, le message pour ouvrir à 22 h 15, celui pour refermer à 7 h](images/soiree.svg)

Les messages partent seulement quand aérer est utile.

- **Prévision du soir** : elle donne les deux heures à l'avance. Vous choisissez quand la recevoir, entre 17 h et 23 h. S'il faut ouvrir plus tôt, elle part 30 minutes avant l'heure d'ouvrir.
- **Notification pour ouvrir** : elle part quand il fait vraiment plus frais dehors.
- **Notification pour refermer** : elle part 30 minutes avant l'heure. Elle disparaît après 2 heures.

Les deux dernières sont au choix : désactivée, standard ou urgente. Une notification **urgente** s'affiche même en mode Concentration.

![Selon l'heure : les standards sont désactivées la nuit, les urgentes arrivent alors en standard](images/heures-notifications.svg)

Sur la page Réglages, chaque genre a son interrupteur :

- **Activées** (cloche orange) : vous recevez les notifications à toute heure.
- **Limitées** (cloche bleue avec un Z) : elles sont désactivées aux heures affichées dessous.

Au départ, les deux sont limitées de 23 h à 7 h. Pour les urgentes, deux réglages de plus :

- Le bouton « + » ajoute une seconde plage, par exemple pendant le travail.
- **Les remplacer par des standards** : allumé au départ. Pendant ces heures, vous êtes prévenu quand même, sans urgence. Éteint, vous ne recevez rien.

## 4. Décrire les pièces

Allez dans **Paramètres, Appareils et services, À la fraîche**. Choisissez **Ajouter une pièce**, une fois par pièce.

| Question | Quoi répondre |
|---|---|
| Nom de la pièce | Celui que vous employez : « Séjour », « Chambre » |
| Thermomètre | À l'ombre, loin d'une vitre, d'un radiateur et d'un appareil qui chauffe |
| Pièce de Home Assistant | Laissez vide : celle du même nom est prise, sinon celle du thermomètre |
| Surface au sol | En m² |
| Inertie | Voir ci-dessous |

### Choisir l'inertie

L'inertie dit si la pièce garde longtemps la chaleur ou la fraîcheur. Regardez ce que touche l'air de la pièce.

| Choix | Votre pièce |
|---|---|
| Légère | Ossature bois, combles aménagés, plaques de plâtre partout, parquet sur solives |
| Moyenne | Murs isolés par l'intérieur, sol carrelé |
| Lourde | Murs en pierre, en brique ou en béton sans isolant côté pièce, dalle épaisse |

Vous hésitez ? Prenez « moyenne ».

## 5. Décrire chaque fenêtre

![Mesurer les vitres sans le cadre, puis lire l'orientation à la boussole, face à la vitre](images/mesurer-fenetre.svg)

### Mesurer la vitre

Mesurez le verre seul, sans le cadre : largeur × hauteur, en mètres. Additionnez les vitres d'une même fenêtre. Une vitre de 50 cm sur 120 cm fait 0,5 × 1,2 = 0,6 m².

Si vous n'avez que les dimensions de la fenêtre avec son cadre, multipliez sa surface par 0,7.

### Trouver l'orientation

Dans la pièce, placez-vous face à la fenêtre et regardez dehors, droit devant. La direction que donne la boussole est l'orientation de la fenêtre. Éloignez le téléphone du métal et du volet, qui faussent la mesure.

Sans boussole, ouvrez un plan de votre rue avec le nord en haut. Une fenêtre qui donne vers le bas du plan regarde le sud.

Choisissez l'une des 8 directions, ou indiquez les degrés : nord 0, est 90, sud 180, ouest 270.

### En façade ou dans le toit

Choisissez « Dans le toit » pour une fenêtre inclinée. En été, elle reçoit bien plus de soleil qu'une fenêtre de façade.

### Obstacle (facultatif)

- **Maison ou arbres en face** : remplissez « Soleil caché en dessous de ».
- **Balcon ou avancée de toit** : remplissez « Soleil caché au-dessus de ».

L'obstacle se donne en degrés au-dessus de l'horizon. Une maison d'en face dont le toit dépasse le milieu de votre fenêtre de 4 m, à 10 m de distance, cache le soleil sous 22° environ. Laissez vide si vous n'êtes pas sûr.

### Piloter ce volet

Décochez cette case pour un volet que l'intégration ne doit jamais bouger. Elle tient quand même compte du soleil qui entre par cette fenêtre.

Un même volet peut couvrir plusieurs fenêtres d'une pièce. Déclarez-les toutes avec ce volet : il n'y aura qu'une décision.

## 6. Observer quelques jours

Au départ, **Pilotage réel** est éteint : aucun volet ne bouge. Ouvrez **À la fraîche** dans le bandeau.

![La page Réglages : l'état et la dernière décision, les réglages principaux, puis chaque pièce](images/page-reglages.svg)

Un jour de soleil, vérifiez deux choses :

- **Le volet se fermerait un peu avant le soleil sur la vitre.** Sinon, corrigez l'orientation.
- **Le maximum prévu ressemble à la réalité**, volets ouverts. Il s'améliore avec les mesures.

## 7. Allumer le pilotage réel

1. Désactivez les automatisations qui ferment déjà ces volets à cause du soleil.
2. Allumez **Pilotage réel**, un jour où vous êtes à la maison.

Vous pouvez toujours bouger un volet vous-même. Il est alors laissé tranquille 2 heures ou plus.

## 8. Matin, soir et absence (facultatif)

Ces fonctions sont sur la page Réglages, éteintes au départ. Elles agissent sur les volets pilotés, rangés par zones, et en simulation tant que **Pilotage réel** est éteint.

| Interrupteur | Ce qu'il fait |
|---|---|
| **Ouverture du matin** | Ouvre les volets à l'heure choisie, jamais avant le lever du soleil |
| **Refermer si trop de soleil** | Un volet ouvert à la main le matin se referme une fois, après 20 minutes, si le soleil chauffe trop. Rouvert, il reste ouvert |
| **Fermeture du soir** | Ferme une fois par soir. Décalage réglable, **avant** ou **après** le coucher du soleil |
| **Seulement si personne n'est passé** | Pas de fermeture si, depuis 4 h du matin, un volet a été bougé à la main ou une personne suivie était là |
| **Je suis absent** | Garde fermés les volets de la zone absent jusqu'à votre retour. **Arrêter à une date** : l'absence s'éteint seule au jour et à l'heure choisis |

- Un volet que vous avez bougé le matin n'est pas ouvert d'office. Un volet que le soleil ferait refermer aussitôt s'ouvre après le passage du soleil.
- **Portes-fenêtres :** pour un volet qui doit rester ouvert quand vous sortez, décochez **Piloter ce volet**. Il ne sera jamais fermé.
- Un volet fermé laisse moins passer l'air : pensez-y les soirs d'aération.

| Zone | Ses volets |
|---|---|
| **Zone vie** | S'ouvrent le matin à l'heure de la zone vie, se ferment le soir |
| **Zone chambres** | S'ouvrent à leur propre heure, se ferment le soir |
| **Zone absent** | Fermés pendant toute une absence. Les autres continuent comme d'habitude |

Au départ, les volets des pièces nommées « chambre » sont en zone chambres, les autres en zone vie, et tous en zone absent. Pour changer les zones ou choisir les personnes à suivre : **Configurer**, **Zones des volets et absence**. Avec des personnes choisies, vous êtes compté absent quand elles sont toutes parties depuis 30 minutes.

Si Redoux pilote déjà vos volets, laissez ces interrupteurs éteints.

## Au quotidien

![La page Aération : la prochaine plage pour ouvrir, puis le détail de chaque pièce](images/page-aeration.svg)

Aérez quand vous le pouvez. Si vous n'ouvrez pas, la protection par les volets reste la même.

### Trop sombre ou trop chaud

- **Un volet se ferme trop souvent ?** Montez la température d'un degré, ou choisissez **Lumière**.
- **La maison reste trop chaude ?** Baissez la température, ou choisissez **Fraîcheur**.

### Tous les réglages

| Réglage | Effet |
|---|---|
| **Protection solaire** | Ferme et rouvre les volets selon le budget de soleil |
| **Priorité** | **Lumière** : ferme moins, et tolère 1 °C au-dessus de votre limite. **Équilibre** : le choix de départ. **Fraîcheur** : vise 1 °C sous votre limite |
| **Conseils d'aération** | Coupe ou rétablit toutes les notifications d'aération |
| **Anticiper les fortes chaleurs** | Regarde les prévisions sur 7 jours au lieu de 48 heures, pour aérer dès les nuits qui précèdent la chaleur |
| **Heure de la prévision** | 21 h au départ |
| **Isolation de nuit** | Par temps froid, ferme le soir et rouvre le matin. Éteinte au départ |
| **Ouverture au plus tôt** | L'heure avant laquelle aucun volet n'est ouvert le matin |
| **Ouverture des chambres au plus tôt** | La même, pour les chambres. 9 h au départ |

## En cas de problème

- **Un volet ne bouge pas.** Lisez la raison affichée par la pièce, puis vérifiez que **Pilotage réel** est allumé. Après un geste de votre part, le volet est laissé tranquille 2 heures ou plus.
- **Une réparation signale un volet.** Il n'a pas atteint l'état demandé après deux essais. Commandez-le depuis Home Assistant pour vérifier le moteur et la liaison.
- **Une réparation signale la météo.** Les prévisions manquent depuis 3 heures. Vérifiez le service météo. Aucun nouveau volet ne se ferme sans prévisions.
- **Rien ne se ferme alors qu'il fait bon dehors et chaud dedans.** Voir [Par temps froid](FONCTIONNEMENT.md#par-temps-froid).
