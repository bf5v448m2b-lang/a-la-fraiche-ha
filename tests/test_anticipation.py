"""Voir venir la chaleur : prévisions de la semaine, maison qui garde ou perd sa fraîcheur, textes. Les vraies règles, le vrai cœur."""
import math

import pytest

from test_aeration import A, H, TZ, charger, coeur, instant

P = charger("pilotage")
LOURDE = {"k": 0.010, "g": 0.35, "b": 0.015}
LEGERE = {"k": 0.050, "g": 1.4, "b": 0.015}
SUD = {"surface": 1.0, "orientation": 180, "volet": "cover.sud", "piloter": True}


def dehors_qui_chauffe(depart, jours, avant=17.0, apres=29.0):
    """Doux, puis très chaud à partir de `jours` après `depart`."""
    def dehors(t):
        part = max(0.0, min(1.0, ((t - depart) / 86400 - jours) * 1.5 + 0.5))
        return avant + part * (apres - avant) + 6 * math.cos(2 * math.pi * (A.heure_du_jour(t, TZ) - 17.5) / 24)
    return dehors


def calcul(t, dehors, modele=LOURDE, dedans=22.8, anticiper=True, ouverte=False, jours=7):
    points = [[t + i * H, dehors(t + i * H), 10.0] for i in range(24 * jours)]
    piece = {"fenetres": [SUD], "limite": 25.0, "mesure": (dedans, t), "derniere": None, "modele": modele, "k_aeration": 0.05, "ouverte": ouverte}
    return P.calculer({"h": t, "moment": A.local(t, TZ), "latitude": 47.0, "longitude": 0.0, "points": points[:60],
                       "loin": points[36:] if anticiper else None, "dehors": dehors(t), "nuages": 10.0, "priorite": "equilibre", "coucher_h": 1.0,
                       "matin_h": 10.0, "virtuels": [], "etats": {"cover.sud": "open", "positions": {"cover.sud": 100}}, "pieces": {"p": piece}})


SOIR = instant("21:00", 10, 5)


def test_maison_lourde_aeree_avant_la_chaleur():
    dehors = dehors_qui_chauffe(SOIR, 4)
    maison = calcul(SOIR, dehors)["aeration"]
    assert maison["debut"] is not None and maison["raison"] == "aerer" and maison["attente"] is None
    assert 48 < maison["anticipe"]["h"] < 168 and maison["anticipe"]["limite"] == 25.0
    # Éteinte, la fonction ne regarde que 48 heures : rien à faire ce soir.
    sans = calcul(SOIR, dehors, anticiper=False)["aeration"]
    assert sans["debut"] is None and sans["raison"] == "inutile" and sans["attente"] is None and sans["anticipe"] is None


def test_maison_legere_ne_se_derange_pas_trop_tot():
    """Elle aurait tout perdu avant l'arrivée de la chaleur : on le dit, sans demander d'ouvrir."""
    maison = calcul(SOIR, dehors_qui_chauffe(SOIR, 5), LEGERE)["aeration"]
    assert maison["debut"] is None and maison["raison"] == "inutile" and maison["attente"]["tot"] and maison["anticipe"] is None


def test_semaine_douce_ou_froide():
    assert calcul(SOIR, dehors_qui_chauffe(SOIR, 99))["aeration"]["attente"] is None
    froid = calcul(SOIR, dehors_qui_chauffe(SOIR, 5, avant=8.0))["aeration"]
    assert froid["raison"] == "froid" and froid["attente"] is None and froid["debut"] is None       # la maison garde sa chaleur


def test_chaleur_dans_les_deux_jours_n_est_pas_une_anticipation():
    maison = calcul(SOIR, dehors_qui_chauffe(SOIR, 0.5), dedans=24.0)["aeration"]
    assert maison["debut"] is not None and maison["anticipe"] is None


def test_jamais_sous_la_fraicheur_suffisante():
    """Pièce déjà à 20 °C pour une limite de 25 °C : on ne la refroidit pas davantage, même avant une canicule."""
    assert calcul(SOIR, dehors_qui_chauffe(SOIR, 4), dedans=20.0)["aeration"]["debut"] is None


def test_sans_prevision_lointaine():
    dehors = dehors_qui_chauffe(SOIR, 4)
    assert calcul(SOIR, dehors, jours=2)["aeration"]["attente"] is None
    assert A.suite_meteo(None, A.local(SOIR, TZ), 47.0, 0.0) == [] and A.chaleur_lointaine(22.0, LOURDE, 25.0, [], []) is None


def test_la_nuit_se_deroule_et_dit_pourquoi():
    """Message du soir, page et alerte donnent la raison ; le créneau va à son terme."""
    dehors, mem, recus, dedans = dehors_qui_chauffe(SOIR, 4), A.memoire_vide(), [], 22.8
    t, pages = SOIR, set()
    while t < SOIR + 12 * H:
        creneau = mem["creneau"]
        ouverte = bool(creneau and creneau["ouvert"] and not creneau["finie"])
        maison = calcul(t, dehors, dedans=dedans, ouverte=ouverte)["aeration"]
        vue = {"h": t, "maison": maison, "dehors": (dehors(t), t), "meteo": dehors(t), "au_soleil": False, "temps": "sunny",
               "dedans": {"p": (dedans, t)}, "points": [], "heure_annonce": 21.0, "forte_chaleur": False, "chaud": False, "prevenir_ouvrir": True,
               "muets": {f: ("00:00", "00:00") for f in ("creneau", "ouvrir", "fermer")}, "clim": None}
        recus += A.passer(mem, vue, {"p": "Chambre"}, TZ)
        pages.add(A.anticipation(mem["creneau"], t, TZ))
        if ouverte:
            dedans -= 0.03
        t += 300
    raison = "C'est en prévision de la chaleur : sans aérer, la maison dépasserait 25 °C "
    assert recus[0][0] in ("creneau", "ouvrir") and raison in recus[0][1]
    assert [f for f, _t in recus].count("fermer") == 1
    assert any(p.startswith(raison) for p in pages)


def test_textes():
    vue = {"h": SOIR, "maison": {"debut": None, "raison": "inutile", "attente": {"h": 100.0, "limite": 25.0, "tot": True}, "plans": {}, "comptees": []},
           "dehors": None, "meteo": 17.0, "au_soleil": False}
    jour = A.dire_jour(SOIR + 100 * H, SOIR, TZ)
    assert A.explication(A.memoire_vide(), vue, TZ).startswith(
        "Chaleur en vue : sans aérer, la maison dépasserait 25 °C %s. Il est encore trop tôt pour aérer" % jour)
    assert [A.dire_jour(SOIR + d * 24 * H, SOIR, TZ) for d in (0, 1, 7)] == ["aujourd'hui", "demain", "dans une semaine"]
    assert jour in A.JOURS and A.anticipation(None, SOIR, TZ) == "" == A.anticipation({"debut": 1}, SOIR, TZ)


@pytest.mark.parametrize(("dehors", "au_soleil", "meteo", "attendu"), [
    ((18.0, SOIR), False, 17.0, (18.0, False)), (None, False, 17.0, (17.0, True)), ((18.0, SOIR - 2 * H), False, 17.0, (17.0, True)),
    ((31.0, SOIR), True, 17.0, (17.0, True)), ((18.0, SOIR - 2 * H), False, None, (18.0, False)), (None, False, None, (None, False))])
def test_temperature_exterieure_affichee(dehors, au_soleil, meteo, attendu):
    """Thermomètre muet, ancien ou au soleil : la météo prend sa place."""
    assert A.dehors_affiche({"h": SOIR, "dehors": dehors, "au_soleil": au_soleil, "meteo": meteo}) == attendu
