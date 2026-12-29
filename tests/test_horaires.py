"""Ouverture du matin, fermeture du soir et absence (règles pures de pilotage.py)."""
import os
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_pilotage import H, MIN, P, contexte, ferme_par_nous, volet  # noqa: E402

H0 = 100 * H
JOUR = contexte()["jour"]


def c(h=H0, **autres):
    base = {"absent": False, "matin": False, "soir": False, "soir_passe": False, "debut_jour": H0 - 6 * H}
    return contexte(h, **dict(base, **autres))


def decider(mem, etat, ctx, reel=True):
    return P.decider(mem, etat, ctx, reel)


def executer(mem, etat, h):
    """Le volet atteint l'état demandé, une minute après l'ordre."""
    assert P.observer(mem, etat, 100 if etat == "open" else 0, h + MIN) == "nous"


def test_matin_ouvre_une_seule_fois():
    m = volet("closed")
    d = decider(m, "closed", c(matin=True))
    assert d["action"] == "ouvrir" and d["motif"] == "matin"
    executer(m, "open", H0)
    assert m["matin"] == JOUR and m["notre"] is None
    # Refermé ensuite par quelqu'un d'autre : on ne le rouvre pas.
    assert decider(m, "closed", c(H0 + 3 * H, matin=True))["action"] is None


def test_matin_laisse_ce_qu_une_personne_a_ferme_ce_matin():
    m = volet("open")
    P.observer(m, "closed", 0, H0 - 3 * H)
    assert m["main"] == H0 - 3 * H
    assert decider(m, "closed", c(matin=True))["action"] is None


def test_matin_ouvre_ce_qui_a_ete_ferme_hier_soir():
    m = volet("open")
    P.observer(m, "closed", 0, H0 - 10 * H)
    assert decider(m, "closed", c(matin=True))["action"] == "ouvrir"


def test_matin_attend_le_soleil_puis_rouvre_apres_lui():
    m = volet("closed")
    avant = {"bientot": True, "en_face": False}           # le soleil n'est pas encore sur la vitre
    assert decider(m, "closed", c(matin=True, **avant))["action"] is None and m["notre"] == "soleil"
    assert decider(m, "closed", c(H0 + H, matin=True, **avant))["action"] is None
    d = decider(m, "closed", c(H0 + 8 * H, en_face=False))
    assert d["action"] == "ouvrir" and d["motif"] == "soleil"


def test_matin_deja_ouvert_est_fait():
    m = volet("open")
    decider(m, "open", c(matin=True))
    assert m["matin"] == JOUR


def test_soir_ferme_une_fois_puis_respecte_la_reouverture():
    m = volet("open")
    d = decider(m, "open", c(soir=True, soir_passe=True))
    assert d["action"] == "fermer" and d["motif"] == "soir"
    executer(m, "closed", H0)
    assert m["soir"] == JOUR and m["notre"] == "soir"
    assert decider(m, "closed", c(H0 + H, soir_passe=True))["action"] is None
    P.observer(m, "open", 100, H0 + H)
    assert decider(m, "open", c(H0 + H + 30 * MIN, soir=True, soir_passe=True))["action"] is None


def test_soir_pas_de_fermeture_apres_un_geste():
    m = volet("closed")
    P.observer(m, "open", 100, H0 - 30 * MIN)
    assert decider(m, "open", c(soir=True, soir_passe=True))["action"] is None and m["soir"] == JOUR


def test_ferme_le_soir_sans_ouverture_du_matin_reste_ferme():
    m = ferme_par_nous(motif="soir")
    assert decider(m, "closed", c(H0 + H))["action"] is None
    assert decider(m, "closed", c(H0 + 2 * H, matin=True))["action"] == "ouvrir"


def test_ferme_pour_le_soleil_ne_rouvre_pas_apres_la_fermeture_du_soir():
    m = ferme_par_nous()
    assert decider(m, "closed", c(soir=True, soir_passe=True))["action"] is None


def test_absence_ferme_puis_rouvre_au_retour():
    m = volet("open")
    d = decider(m, "open", c(absent=True, matin=True))
    assert d["action"] == "fermer" and d["motif"] == "absence"
    executer(m, "closed", H0)
    assert m["notre"] == "absence"
    assert decider(m, "closed", c(H0 + H, absent=True))["action"] is None
    d = decider(m, "closed", c(H0 + 2 * H))
    assert d["action"] == "ouvrir" and d["motif"] == "absence"


def test_absence_retour_de_nuit_reste_ferme():
    m = ferme_par_nous(motif="absence")
    assert decider(m, "closed", c(soleil_leve=False))["action"] is None


def test_absence_ne_rouvre_pas_ce_qui_etait_deja_ferme():
    m = volet("closed")
    decider(m, "closed", c(absent=True))
    assert decider(m, "closed", c(H0 + H))["action"] is None


def test_absence_un_geste_est_respecte_deux_heures():
    m = volet("closed")
    P.observer(m, "open", 100, H0)
    assert decider(m, "open", c(H0 + H, absent=True))["action"] is None
    assert decider(m, "open", c(H0 + 3 * H, absent=True))["action"] == "fermer"


def test_simulation_marque_fait():
    m = volet("closed")
    assert decider(m, "closed", c(matin=True), reel=False)["action"] == "ouvrir" and m["matin"] == JOUR
    m = volet("open")
    assert decider(m, "open", c(soir=True), reel=False)["action"] == "fermer" and m["soir"] == JOUR
    P.quitter_simulation(m)
    assert m["soir"] is None


def test_simulation_la_fermeture_du_soir_ne_dure_pas_au_dela_de_la_matinee():
    m = volet("open")
    decider(m, "open", c(soir=True, soir_passe=True), reel=False)
    assert m["virtuel"] and m["notre"] == "soir"
    decider(m, "open", c(H0 + 24 * H, jour="2042-07-16", heure=10.5), reel=False)
    assert not m["virtuel"] and m["notre"] is None


def test_personnes_parties_depuis_une_demi_heure():
    mem = {}
    assert not P.absence_par_les_personnes(mem, [], H0)
    assert not P.absence_par_les_personnes(mem, ["not_home", "Travail"], H0)
    assert not P.absence_par_les_personnes(mem, ["not_home", "Travail"], H0 + 29 * MIN)
    assert P.absence_par_les_personnes(mem, ["Travail", "not_home"], H0 + 30 * MIN)
    for doute in ("home", "unknown", "unavailable", None):
        assert not P.absence_par_les_personnes(mem, ["not_home", doute], H0 + H) and mem["parti"] is None


def test_coucher_du_soleil():
    midi = datetime(2043, 7, 15, 10, 0, tzinfo=timezone.utc)
    soir = P.coucher(midi, 47.0, 0.0)
    assert 19 <= soir.hour <= 20


if __name__ == "__main__":
    echecs = 0
    for nom, essai in sorted((n, f) for n, f in globals().items() if n.startswith("test_") and callable(f)):
        try:
            essai()
            print("  OK    " + nom)
        except Exception as err:  # noqa: BLE001
            echecs += 1
            print("  ÉCHEC %s : %r" % (nom, err))
    print("RESULTAT: %s" % ("OK" if not echecs else "ÉCHEC (%d)" % echecs))
    sys.exit(1 if echecs else 0)


def matin_au_soleil(h, **autres):
    return c(h, **dict({"refermer": True, "fin_matin": H0 + 2 * H, "demande": True, "en_face": True, "reste_h": 5.0}, **autres))


def test_rouvert_le_matin_referme_une_seule_fois():
    m = volet("closed")
    assert P.observer(m, "open", 100, H0) == "geste"
    assert decider(m, "open", matin_au_soleil(H0 + 5 * MIN))["action"] is None                      # vingt minutes d'abord
    assert decider(dict(m), "open", matin_au_soleil(H0 + 21 * MIN, refermer=False))["action"] is None
    d = decider(m, "open", matin_au_soleil(H0 + 21 * MIN))
    assert d["action"] == "fermer" and d["motif"] == "soleil" and "ce matin" in d["raison"]
    executer(m, "closed", H0 + 21 * MIN)
    P.observer(m, "closed", 0, H0 + 35 * MIN)
    # Rouvert de nouveau : c'est un choix, il reste ouvert.
    assert P.observer(m, "open", 100, H0 + 40 * MIN) == "geste" and m["passage"]
    assert decider(m, "open", matin_au_soleil(H0 + 70 * MIN))["action"] is None


def test_reouverture_l_apres_midi_ou_sans_exces_de_soleil_respectee():
    m = volet("closed")
    P.observer(m, "open", 100, H0)
    assert decider(dict(m), "open", matin_au_soleil(H0 + 30 * MIN, fin_matin=H0 - H))["action"] is None
    assert decider(dict(m), "open", matin_au_soleil(H0 + 30 * MIN, demande=False))["action"] is None


def test_quelqu_un_est_passe():
    assert P.quelqu_un({}, H0) is None and P.quelqu_un({"sur_place": H0 - 1, "personne_vue": H0 - 1}, H0) is None
    assert "bougé à la main" in P.quelqu_un({"sur_place": H0 + 1}, H0) and "personne suivie" in P.quelqu_un({"personne_vue": H0 + 1}, H0)


def test_forte_chaleur_annoncee():
    tz = ZoneInfo("Europe/Paris")
    h = datetime(2043, 7, 15, 7, 0, tzinfo=timezone.utc).timestamp()

    def points(maxis, mini):
        """Une valeur par heure : le maximum l'après-midi, le minimum la nuit."""
        res = []
        for i in range(24 * 5):
            local = datetime.fromtimestamp(h + i * H, tz)
            j = (local.date() - datetime.fromtimestamp(h, tz).date()).days
            res.append([h + i * H, maxis[min(j, len(maxis) - 1)] if 12 <= local.hour < 18 else mini, 0])
        return res
    assert P.forte_chaleur(points([24, 24, 30, 20], 12), h, tz)             # une canicule après-demain
    assert not P.forte_chaleur(points([24, 24, 24, 35], 12), h, tz)         # trop loin pour l'instant
    assert P.forte_chaleur(points([26, 26, 20], 17), h, tz)
    assert not P.forte_chaleur(points([26, 26, 26], 12), h, tz)             # les nuits rafraîchissent la maison
    assert not P.forte_chaleur(points([26, 20, 20], 17), h, tz) and not P.forte_chaleur([], h, tz)
