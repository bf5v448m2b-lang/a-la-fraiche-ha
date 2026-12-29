"""Assistant, reprise de Redoux, sous-entrées « Pièce », options, traductions."""
import json
import os
import re

import pytest
from homeassistant.config_entries import SOURCE_RECONFIGURE, SOURCE_USER
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.a_la_fraiche import maison
from custom_components.a_la_fraiche.const import DOMAIN, TITRE

from .conftest import METEO, NORD, OUEST, RACINE, SUD, THERMOMETRE, creer_entree, fenetre, monter, piece

DOSSIER = os.path.join(RACINE, "custom_components", DOMAIN)


def redoux(hass, pilotes=None):
    pieces = [{"cle": "sejour", "nom": "Séjour", "sonde": THERMOMETRE, "fenetres": [
                  {"surface": 2.0, "orientation": 180, "volet": SUD, "transmission_volet_ferme": 0.05},
                  {"surface": 1.0, "orientation": 270, "volet": OUEST}, {"surface": 0.5, "orientation": 0}]},
              {"cle": "bureau", "nom": "Bureau", "sonde": "sensor.exemple_bureau", "fenetres": [
                  {"surface": 1.2, "orientation": 0, "volet": NORD}]},
              {"cle": "couloir", "nom": "Couloir", "sonde": "sensor.exemple_couloir"}]
    options = {"meteo": {"previsions": METEO, "nuages": "sensor.exemple_nuages"}, "exterieur": {"sonde": "sensor.exemple_dehors"},
               "notifications": {"services": ["notify.mobile_app_exemple"]}, "volets_pilotage": {"volets": pilotes or []}}
    entree = MockConfigEntry(domain="chauffage_predictif", title="Redoux", options=options, subentries_data=[
        {"subentry_type": "piece", "title": p["nom"], "unique_id": p["cle"], "data": p} for p in pieces]
        + [{"subentry_type": "zone", "title": "Jour", "unique_id": "JOUR", "data": {"code": "JOUR"}}])
    entree.add_to_hass(hass)
    return entree


def suggestions(resultat):
    return {str(c): (c.description or {}).get("suggested_value") for c in resultat["data_schema"].schema}


async def ouvrir(hass):
    return await hass.config_entries.flow.async_init(DOMAIN, context={"source": SOURCE_USER})


async def suite(hass, r, saisie, messages=None, plages=None):
    """Valide un écran ; après celui de la maison, les écrans des notifications sont validés aussi, tels que proposés."""
    if r["type"] is FlowResultType.MENU:                                     # Redoux est là : on continue quand même
        r = await hass.config_entries.flow.async_configure(r["flow_id"], {"next_step_id": "continuer"})
    r = await hass.config_entries.flow.async_configure(r["flow_id"], saisie)
    for nom, reponse in (("notifications", messages), ("plages", plages)):
        if r["type"] is FlowResultType.FORM and r["step_id"] == nom and not r["errors"]:
            r = await hass.config_entries.flow.async_configure(r["flow_id"], reponse or proposees(r))
    return r


def proposees(r):
    """Ce que renvoie l'écran validé sans rien toucher."""
    return r["data_schema"]({c: v for c, v in suggestions(r).items() if v})


async def suite_piece(hass, r, saisie):
    return await hass.config_entries.subentries.async_configure(r["flow_id"], saisie)


MESSAGES = {"message_creneau": True, "heure_annonce": "18:30:00", "alerte_ouvrir": "urgente", "alerte_fermer": "non",
            "calme": True, "sourdine": False, "discret": False}
PLAGE = {"calme_debut": "22:30:00", "calme_fin": "07:00:00"}
REGLAGES_MESSAGES = dict(MESSAGES, heure_annonce="18:30", calme_debut="22:30", calme_fin="07:00")
SALON = {"nom": "Salon", "thermometre": THERMOMETRE, "surface": 20, "inertie": "lourde"}
BAIE = {"surface_vitree": 4, "orientation": "so", "emplacement": "facade", "volet": SUD, "piloter": True, "obstacle": {},
        "autre": False}


# ------------------------------------------------------------------ assistant
async def test_assistant_sans_redoux(hass, monde):
    r = await ouvrir(hass)
    assert r["type"] is FlowResultType.FORM and r["step_id"] == "user" and not r["errors"]
    r = await suite(hass, r, {"meteo": METEO, "limite": 26},
                    dict(MESSAGES, notification="notify.mobile_app_exemple"), PLAGE)
    assert r["type"] is FlowResultType.CREATE_ENTRY and r["title"] == TITRE
    await hass.async_block_till_done(wait_background_tasks=True)
    entree = r["result"]
    assert dict(entree.options) == {"meteo": METEO, "notification": "notify.mobile_app_exemple", "panneau": True,
                                    "reglages": dict(REGLAGES_MESSAGES, limite=26.0)} and not entree.subentries
    assert (await ouvrir(hass))["reason"] == "single_instance_allowed"


async def test_meteo_verifiee(hass, monde):
    r = await ouvrir(hass)
    hass.states.async_set("weather.jours", "sunny", {"supported_features": 1})
    r = await suite(hass, r, {"meteo": "weather.jours"})
    assert r["errors"] == {"meteo": "meteo_sans_heures"}
    monde.panne = True
    r = await suite(hass, r, {"meteo": METEO})
    assert r["errors"] == {"meteo": "meteo_muette"}
    monde.panne, monde.heures = False, 14
    r = await suite(hass, r, {"meteo": METEO})
    assert r["errors"] == {"meteo": "meteo_trop_courte"}
    monde.heures = 48
    hass.states.async_set("sensor.exemple_nuages", "unavailable")
    r = await suite(hass, r, {"meteo": METEO, "nuages": "sensor.exemple_nuages"})
    assert r["errors"] == {"nuages": "nuages_illisibles"}
    r = await suite(hass, r, {"meteo": METEO})
    assert r["type"] is FlowResultType.CREATE_ENTRY


async def test_reprise_de_redoux(hass, monde):
    entree_redoux = redoux(hass, pilotes=[SUD, NORD])
    hass.states.async_set("sensor.exemple_nuages", "20")
    avant = (dict(entree_redoux.options), {i: dict(s.data) for i, s in entree_redoux.subentries.items()})
    r = await ouvrir(hass)
    assert r["type"] is FlowResultType.MENU and r["step_id"] == "avertissement"
    r = await hass.config_entries.flow.async_configure(r["flow_id"], {"next_step_id": "continuer"})
    s = suggestions(r)
    assert (s["thermometre"], s["nuages"]) == ("sensor.exemple_dehors", "sensor.exemple_nuages")
    r = await suite(hass, r, {"meteo": METEO, "nuages": "sensor.exemple_nuages"})
    assert r["step_id"] == "redoux"
    assert r["data_schema"]({}) == {"pieces": ["sejour", "bureau"]}          # le couloir n'a pas de fenêtre
    r = await suite(hass, r, {"pieces": ["sejour", "bureau"]})
    assert r["step_id"] == "piece_redoux" and r["description_placeholders"]["piece"] == "Séjour"
    r = await suite(hass, r, {"surface": 30, "inertie": "lourde"})
    assert r["description_placeholders"] == {"piece": "Bureau", "rang": "2", "total": "2", "fenetres": "1"}
    assert r["data_schema"]({"surface": 10}) == {"surface": 10, "inertie": "lourde"}
    r = await suite(hass, r, {"surface": 10, "inertie": "moyenne"})
    assert r["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done(wait_background_tasks=True)
    assert r["description"] == "reprise"                                     # le mot de la fin ne demande pas de les recréer
    sejour, bureau = [dict(s.data) for s in r["result"].subentries.values()]
    assert r["result"].options["notification"] == "notify.mobile_app_exemple"
    assert sejour["nom"] == "Séjour" and sejour["thermometre"] == THERMOMETRE and sejour["surface"] == 30
    assert sejour["fenetres"][0] == {"surface": 2.0, "orientation": 180.0, "inclinaison": 90, "volet": SUD, "piloter": True,
                                     "transmission": 0.05}
    assert sejour["fenetres"][1]["piloter"] is False                         # Redoux ne pilote pas ce volet
    assert sejour["fenetres"][2]["volet"] is None and bureau["fenetres"][0]["volet"] == NORD
    assert r["result"].runtime_data.volets == [SUD, NORD]
    assert (dict(entree_redoux.options), {i: dict(s.data) for i, s in entree_redoux.subentries.items()}) == avant


async def test_redoux_present(hass, monde):
    redoux(hass)
    r = await ouvrir(hass)
    r = await hass.config_entries.flow.async_configure(r["flow_id"], {"next_step_id": "utiliser_redoux"})
    assert r["type"] is FlowResultType.ABORT and r["reason"] == "utiliser_redoux" and not hass.config_entries.async_entries(DOMAIN)


async def test_ne_rien_reprendre(hass, monde):
    redoux(hass)
    r = await suite(hass, await ouvrir(hass), {"meteo": METEO})
    r = await suite(hass, r, {"pieces": []})
    assert r["type"] is FlowResultType.CREATE_ENTRY and not r["result"].subentries


# ------------------------------------------------------------------ pièces et fenêtres
async def test_ajouter_une_piece(hass, monde):
    entree = creer_entree([])
    await monter(hass, entree)
    r = await hass.config_entries.subentries.async_init((entree.entry_id, "piece"), context={"source": SOURCE_USER})
    assert r["step_id"] == "piece"
    r = await suite_piece(hass, r, SALON)
    assert r["step_id"] == "fenetre"
    r = await suite_piece(hass, r, dict(BAIE, orientation="nulle part"))
    assert r["errors"] == {"orientation": "orientation_invalide"}
    r = await suite_piece(hass, r, dict(BAIE, obstacle={"hauteur_min": 40, "hauteur_max": 30}))
    assert r["errors"] == {"base": "obstacle_invalide"}
    r = await suite_piece(hass, r, dict(BAIE, autre=True, obstacle={"hauteur_min": 10}))
    assert r["step_id"] == "fenetre" and r["description_placeholders"]["nombre"] == "1" and not r["errors"]
    r = await suite_piece(hass, r, {"surface_vitree": 0.8, "orientation": "200°", "emplacement": "toit", "piloter": True,
                                    "obstacle": {}, "autre": False})
    assert r["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done(wait_background_tasks=True)
    donnees = next(iter(entree.subentries.values())).data
    assert donnees["fenetres"] == [
        {"surface": 4.0, "orientation": 225.0, "inclinaison": 90, "volet": SUD, "piloter": True, "hauteur_min": 10.0},
        {"surface": 0.8, "orientation": 200.0, "inclinaison": 45, "volet": None, "piloter": False}]
    assert hass.states.get("sensor.salon_maximum_prevu") is not None         # rechargée : la pièce a ses entités


async def test_nom_et_volet_deja_pris(hass, monde):
    entree = creer_entree()
    await monter(hass, entree)
    r = await hass.config_entries.subentries.async_init((entree.entry_id, "piece"), context={"source": SOURCE_USER})
    r = await suite_piece(hass, r, dict(SALON, nom=" salon "))
    assert r["errors"] == {"nom": "nom_pris"}
    r = await suite_piece(hass, r, dict(SALON, nom="Bureau"))
    r = await suite_piece(hass, r, BAIE)
    assert r["errors"] == {"volet": "volet_pris"}


async def test_volets_proposes(hass, monde):
    for classe in ("awning", "garage", "door", "gate", "curtain", "window", "damper"):
        monde.volet("cover.exemple_" + classe, "open", classe)
    monde.volet("cover.exemple_blind", "open", "blind")
    monde.volet("cover.exemple_shade", "open", "shade")
    monde.volet("cover.exemple_libre", "open", None)
    monde.volet("cover.exemple_ouvrir", "open", "shutter", capacites=1)
    entree = creer_entree([])
    await monter(hass, entree)
    r = await hass.config_entries.subentries.async_init((entree.entry_id, "piece"), context={"source": SOURCE_USER})
    r = await suite_piece(hass, r, SALON)
    selecteur = {str(c): v for c, v in r["data_schema"].schema.items()}["volet"]
    assert set(selecteur.config["include_entities"]) == {SUD, NORD, OUEST, "cover.exemple_blind", "cover.exemple_shade",
                                                         "cover.exemple_libre"}


async def modifier(hass, entree, etape):
    cle = next(iter(entree.subentries))
    r = await hass.config_entries.subentries.async_init((entree.entry_id, "piece"),
                                                        context={"source": SOURCE_RECONFIGURE, "subentry_id": cle})
    assert r["type"] is FlowResultType.MENU
    return await suite_piece(hass, r, {"next_step_id": etape})


async def test_modifier_la_piece(hass, monde):
    entree = creer_entree()
    c = await monter(hass, entree)
    r = await modifier(hass, entree, "piece")
    r = await suite_piece(hass, r, dict(SALON, nom="Séjour"))
    assert r["type"] is FlowResultType.ABORT and r["reason"] == "reconfigure_successful"
    await hass.async_block_till_done(wait_background_tasks=True)
    sous = next(iter(entree.subentries.values()))
    assert sous.title == "Séjour" and "limite" not in sous.data and len(sous.data["fenetres"]) == 1
    assert entree.runtime_data is not c


async def test_modifier_et_supprimer_une_fenetre(hass, monde):
    entree = creer_entree([piece(fenetres=[fenetre(transmission=0.05), fenetre(OUEST, 270.0, hauteur_max=50.0)])])
    await monter(hass, entree)
    r = await modifier(hass, entree, "fenetre_choix")
    r = await suite_piece(hass, r, {"fenetre": "0"})
    r = await suite_piece(hass, r, {"surface_vitree": 3, "orientation": "s", "emplacement": "facade", "volet": SUD,
                                    "piloter": False, "obstacle": {}, "supprimer": False})
    assert r["reason"] == "reconfigure_successful"
    await hass.async_block_till_done(wait_background_tasks=True)
    fenetres = next(iter(entree.subentries.values())).data["fenetres"]
    assert fenetres[0] == fenetre(surface=3.0, piloter=False, transmission=0.05) and entree.runtime_data.volets == [OUEST]
    r = await modifier(hass, entree, "fenetre_choix")
    r = await suite_piece(hass, r, {"fenetre": "1"})
    valeurs = r["data_schema"]({"obstacle": {}})
    r = await suite_piece(hass, r, dict(valeurs, supprimer=True))
    assert r["reason"] == "reconfigure_successful"
    await hass.async_block_till_done(wait_background_tasks=True)
    assert len(next(iter(entree.subentries.values())).data["fenetres"]) == 1


async def test_ajouter_une_fenetre(hass, monde):
    entree = creer_entree()
    await monter(hass, entree)
    r = await modifier(hass, entree, "fenetre")
    r = await suite_piece(hass, r, dict(BAIE, volet=SUD, orientation="o", piloter=True))
    assert r["reason"] == "reconfigure_successful"
    await hass.async_block_till_done(wait_background_tasks=True)
    assert [f["volet"] for f in next(iter(entree.subentries.values())).data["fenetres"]] == [SUD, SUD]


# ------------------------------------------------------------------ options
async def ecran(hass, entree, nom):
    r = await hass.config_entries.options.async_init(entree.entry_id)
    assert r["type"] is FlowResultType.MENU and r["menu_options"] == ["maison", "volets", "notifications"]
    return await hass.config_entries.options.async_configure(r["flow_id"], {"next_step_id": nom})


async def test_options_gardent_les_reglages(hass, monde):
    entree = creer_entree(reglages={"isolation": True}, notification="notify.mobile_app_exemple", nuages="sensor.exemple_nuages")
    await monter(hass, entree)
    r = await ecran(hass, entree, "maison")
    r = await hass.config_entries.options.async_configure(r["flow_id"], {"meteo": METEO, "thermometre": THERMOMETRE})
    assert r["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done(wait_background_tasks=True)
    assert dict(entree.options) == {"meteo": METEO, "thermometre": THERMOMETRE, "panneau": True,
                                    "notification": "notify.mobile_app_exemple", "reglages": {"isolation": True, "limite": 25.0}}


async def test_ecran_des_notifications(hass, monde):
    entree = creer_entree(reglages={"limite": 26.0}, notification="notify.mobile_app_exemple")
    await monter(hass, entree)
    r = await ecran(hass, entree, "notifications")
    proposition = proposees(r)
    assert proposition["heure_annonce"] == "21:00" and proposition["alerte_ouvrir"] == proposition["alerte_fermer"] == "urgente"
    assert proposition["calme"] is proposition["discret"] is proposition["sourdine"] is True
    for heure in ("16:59:00", "23:01:00"):
        r = await hass.config_entries.options.async_configure(r["flow_id"], dict(MESSAGES, heure_annonce=heure))
        assert r["errors"] == {"heure_annonce": "heure_annonce"}
    r = await hass.config_entries.options.async_configure(r["flow_id"], MESSAGES)      # destinataire vidé
    assert r["step_id"] == "plages" and set(r["data_schema"]({})) == set(PLAGE)               # seulement la plage activée
    r = await hass.config_entries.options.async_configure(r["flow_id"], PLAGE)
    assert r["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done(wait_background_tasks=True)
    assert dict(entree.options) == {"meteo": METEO, "reglages": dict(REGLAGES_MESSAGES, limite=26.0)}
    assert hass.states.get("time.a_la_fraiche_heure_de_la_prevision").state == "18:30:00"
    # Aucune plage : pas d'écran de plus, et les heures d'avant sont gardées pour la prochaine fois.
    r = await ecran(hass, entree, "notifications")
    r = await hass.config_entries.options.async_configure(r["flow_id"], dict(MESSAGES, calme=False))
    assert r["type"] is FlowResultType.CREATE_ENTRY and r["data"]["reglages"]["calme_debut"] == "22:30"
    # Urgentes désactivées : la seconde plage n'est demandée que si on l'ajoute.
    r = await ecran(hass, entree, "notifications")
    r = await hass.config_entries.options.async_configure(r["flow_id"], dict(MESSAGES, calme=False, sourdine=True))
    assert r["data_schema"]({}) == {"sourdine_debut": "23:00", "sourdine_fin": "07:00", "jour": False}
    r = await hass.config_entries.options.async_configure(r["flow_id"], {"sourdine_debut": "23:00:00", "sourdine_fin": "07:00:00", "jour": True})
    assert r["step_id"] == "plage_jour" and r["data_schema"]({}) == {"jour_debut": "09:00", "jour_fin": "17:00"}
    r = await hass.config_entries.options.async_configure(r["flow_id"], {"jour_debut": "08:30:00", "jour_fin": "17:00:00"})
    assert r["type"] is FlowResultType.CREATE_ENTRY and (r["data"]["reglages"]["jour"], r["data"]["reglages"]["jour_debut"]) == (True, "08:30")


async def test_climatiseurs_proposes(hass, monde):
    """Ceux qui savent refroidir sont cochés d'avance ; une tête de radiateur n'est jamais proposée ; sans climatiseur, pas de champ."""
    hass.states.async_set("climate.exemple_tete", "heat", {"hvac_modes": ["off", "heat"]})
    r = await ouvrir(hass)
    assert "climatiseurs" not in suggestions(r)
    hass.config_entries.flow.async_abort(r["flow_id"])
    hass.states.async_set("climate.exemple_split", "off", {"hvac_modes": ["off", "heat", "cool", "heat_cool"]})
    r = await ouvrir(hass)
    assert suggestions(r)["climatiseurs"] == ["climate.exemple_split"]
    r = await suite(hass, r, {"meteo": METEO, "climatiseurs": ["climate.exemple_split"]})
    assert r["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done(wait_background_tasks=True)
    entree = r["result"]
    assert entree.runtime_data.climatiseurs == ["climate.exemple_split"]
    r = await ecran(hass, entree, "maison")
    assert suggestions(r)["climatiseurs"] == ["climate.exemple_split"]
    r = await hass.config_entries.options.async_configure(r["flow_id"], {"meteo": METEO})          # champ vidé
    assert r["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done(wait_background_tasks=True)
    assert "climatiseurs" not in entree.options and entree.runtime_data.climatiseurs == []
    r = await ecran(hass, entree, "maison")
    assert suggestions(r)["climatiseurs"] is None                            # proposé, mais plus coché à la place de la personne


# ------------------------------------------------------------------ orientation et textes
@pytest.mark.parametrize(("texte", "degres"), [("n", 0), ("SO", 225), ("112,5", 112.5), ("90°", 90), ("360", 0), ("361", None),
                                               ("", None), ("sud-sud", None)])
def test_orientation(texte, degres):
    assert maison.orientation_en_degres(texte) == degres


def cles(objet, chemin=""):
    if not isinstance(objet, dict):
        return {chemin: set(re.findall(r"{(\w+)}", objet))}
    res = {}
    for c, v in objet.items():
        res.update(cles(v, chemin + "." + c))
    return res


def test_traductions():
    textes = {}
    for langue in ("fr", "en", "de", "nl", "it", "es", "pl"):
        with open(os.path.join(DOSSIER, "translations", langue + ".json"), encoding="utf-8") as f:
            textes[langue] = json.load(f)
    for langue, contenu in textes.items():
        assert cles(textes["fr"]) == cles(contenu), langue       # mêmes clés, mêmes emplacements
        brut = json.dumps(contenu, ensure_ascii=False)
        assert "—" not in brut and "–" not in brut                 # aucun tiret long
        assert not re.search(r"\b(sensor|cover|switch|weather|notify|pyscript)\.\w", brut), langue
    assert set(textes["fr"]["selector"]["orientation"]["options"]) == set(maison.DIRECTIONS)
    assert set(textes["fr"]["selector"]["inertie"]["options"]) == set(maison.INERTIES)
    assert textes["fr"]["config"]["error"] == {c: v for c, v in textes["fr"]["options"]["error"].items() if c != "zones_doubles"}


def test_titre_a_un_seul_endroit():
    with open(os.path.join(DOSSIER, "manifest.json"), encoding="utf-8") as f:
        assert json.load(f)["name"] == "Cool Spell (%s)" % TITRE
    for nom in os.listdir(DOSSIER):
        if nom.endswith(".py") and nom != "const.py":
            with open(os.path.join(DOSSIER, nom), encoding="utf-8") as f:
                assert '"%s"' % TITRE not in f.read(), nom
