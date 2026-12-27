"""Constantes de l'intégration (module pur : aucune importation de Home Assistant)."""

DOMAIN = "a_la_fraiche"
TITRE = "À la fraîche"           # nom affiché : le seul endroit du code où il est écrit

PLATEFORMES = ["sensor", "binary_sensor", "switch", "select", "number", "time"]
TYPE_PIECE = "piece"

# Redoux (chauffage prédictif) : ses pièces et ses fenêtres peuvent être reprises.
DOMAINE_REDOUX = "chauffage_predictif"
CLE_COORDINATION = "volets_coordination"
# Autre moteur qui commande les volets lui-même quand son état vaut « reel ».
ENTITE_AUTRE_PILOTE = "pyscript.chauffage_volets"

CLE_PANNEAU = "panneau"                  # options["panneau"] : page dans le bandeau, oui par défaut
CLE_REGLAGES = "reglages"                # options["reglages"] : réglages changés par les entités, sans rechargement
REGLAGES_DEFAUT = {"pilotage_reel": False, "protection": True, "isolation": False, "aeration": True,
                   "anticiper": True,                      # chaleur cherchée sur 7 jours ; éteint : 48 heures
                   "message_creneau": True, "alerte_ouvrir": "urgente", "alerte_fermer": "urgente",
                   "limite": 25.0, "priorite": "equilibre", "ouverture": "08:00", "heure_annonce": "21:00",
                   "calme": True, "calme_debut": "23:00", "calme_fin": "07:00",            # standards désactivées
                   "sourdine": False, "sourdine_debut": "23:00", "sourdine_fin": "07:00",  # urgentes désactivées
                   "discret": True, "discret_debut": "23:00", "discret_fin": "07:00",      # urgentes envoyées en standard
                   "jour": False, "jour_debut": "09:00", "jour_fin": "17:00"}              # seconde plage du même genre
ALERTES = ["non", "normale", "urgente"]

VERSION_MEMOIRE = 1
TAILLE_JOURNAL = 40
PERIODE_MIN = 5

LIMITE_MIN, LIMITE_MAX = 20.0, 32.0
