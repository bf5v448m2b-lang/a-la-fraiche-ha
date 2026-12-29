"""Constantes de l'intégration (module pur : aucune importation de Home Assistant)."""

DOMAIN = "a_la_fraiche"
TITRE = "À la fraîche"           # nom affiché : le seul endroit du code où il est écrit

PLATEFORMES = ["sensor", "binary_sensor", "switch", "select", "number", "time", "datetime"]
# Écran « Zones des volets et absence » : trois groupes de volets, les volets connus lors du choix, et les personnes suivies.
ZONES = ("vie", "chambres", "absent")
CLE_ZONES = tuple("zone_" + z for z in ZONES)
CLE_CONNUS, CLE_PERSONNES = "volets_connus", "personnes"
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
                   "matin": False, "soir": False, "absent": False,          # fonctions au choix, éteintes au départ
                   "ouverture_chambres": "09:00",
                   "refermer": False,                      # rouvert à la main le matin : refermé une fois si le soleil chauffe trop
                   "soir_apres": 30, "soir_avant": False,  # minutes de décalage, après le coucher du soleil ou avant
                   "soir_vide": False,                     # fermer le soir seulement si personne n'est passé
                   "absent_date": False, "absent_fin": None,               # retour prévu : l'absence s'éteint seule
                   "calme": True, "calme_debut": "23:00", "calme_fin": "07:00",            # standards désactivées
                   "sourdine": True, "sourdine_debut": "23:00", "sourdine_fin": "07:00",   # urgentes désactivées
                   "jour": False, "jour_debut": "09:00", "jour_fin": "17:00",              # seconde plage du même genre
                   "discret": True}                        # pendant ces deux plages, une urgente arrive quand même, en standard
ALERTES = ["non", "normale", "urgente"]

VERSION_MEMOIRE = 1
TAILLE_JOURNAL = 40
PERIODE_MIN = 5

LIMITE_MIN, LIMITE_MAX = 20.0, 32.0
