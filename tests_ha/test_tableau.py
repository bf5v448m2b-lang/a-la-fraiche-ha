"""Page du bandeau : proposée à l'installation, retirable, sans identifiant périmé. Une seule limite pour la maison."""
import json
import os

from homeassistant.components.frontend import async_panel_exists
from homeassistant.components.lovelace.const import LOVELACE_DATA
from homeassistant.config_entries import ConfigEntryDisabler
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.template import Template
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.a_la_fraiche import tableau
from custom_components.a_la_fraiche.const import DOMAIN, TITRE

from .conftest import METEO, creer_entree, monter, piece
from .test_flux import ecran, ouvrir

LIMITE = "number.a_la_fraiche_temperature_maximale"


async def page(hass):
    return await hass.data[LOVELACE_DATA].dashboards[tableau.URL].async_load(False)


def cartes(configuration):
    return [c for v in configuration["views"] for s in v["sections"] for c in s["cards"]]


def textes(hass, configuration):
    return "\n".join(Template(c["content"], hass).async_render(parse_result=False) for c in cartes(configuration)
                     if c["type"] == "markdown")


async def configurer(hass, entree, **saisie):
    r = await ecran(hass, entree, "maison")
    await hass.config_entries.options.async_configure(r["flow_id"], dict({"meteo": METEO, "limite": 25}, **saisie))
    await hass.async_block_till_done(wait_background_tasks=True)


async def test_proposee_par_defaut(hass, monde):
    r = await ouvrir(hass)
    valeurs = r["data_schema"]({"meteo": METEO})
    assert valeurs["panneau"] is True and valeurs["limite"] == 25


async def test_page_de_la_maison(hass, monde):
    entree = creer_entree([piece("pièce de vie"), piece("Cuisine", [])])
    await monter(hass, entree)
    assert async_panel_exists(hass, tableau.URL)
    configuration = await page(hass)
    assert json.loads(json.dumps(configuration)) == configuration
    affiche = textes(hass, configuration)
    if os.environ.get("VOIR_PAGE"):
        with open(os.environ["VOIR_PAGE"], "w", encoding="utf-8") as f:
            f.write(affiche + "\n" + json.dumps(configuration, ensure_ascii=False, indent=1))
    assert "aucun volet ne bouge" in affiche and "Aurait fermé « Volet sud »" in affiche
    assert "| Pièce de vie | 24,0 |" in affiche and "| Fermés de " in affiche and "| Cuisine | 24,0 |" in affiche
    assert "None" not in affiche and "unknown" not in affiche and len(affiche) < 1500
    entites = [c["entity"] for c in cartes(configuration) if "entity" in c]
    entites += [e["entity"] for c in cartes(configuration) for x in c.get("entities", []) for e in (x.get("row", x),) if "entity" in e]
    assert "time.a_la_fraiche_heure_de_la_prevision" in entites and "select.a_la_fraiche_notification_pour_refermer_les_fenetres" in entites
    assert [len(c["entities"]) for c in cartes(configuration) if c["type"] == "entities"] == [14, 21]
    assert len([x for c in cartes(configuration) for x in c.get("entities", []) if x.get("type") == "conditional"]) == 21
    assert LIMITE in entites and all(hass.states.get(e) for e in entites)


async def test_l_aeration_seule_en_premier(hass, monde, freezer):
    """Première page : le créneau et les pièces, aucun réglage ni volet. Les mêmes heures que les capteurs."""
    monde.courbe = lambda m: 19.0 + 9.0 * (6 <= m.hour < 21)
    monde.thermometre(27.0)
    monde.thermometre(28.0, "sensor.exemple_dehors")
    await monter(hass, creer_entree([piece("pièce de vie"), piece("Chambre d'amis", [])], thermometre="sensor.exemple_dehors"))
    configuration = await page(hass)
    assert [v["title"] for v in configuration["views"]] == ["Aération", "Réglages"]
    premiere = dict(configuration, views=configuration["views"][:1])
    affiche = textes(hass, premiere)
    if os.environ.get("VOIR_AERER"):
        with open(os.environ["VOIR_AERER"], "w", encoding="utf-8") as f:
            f.write(affiche)
    assert "## De 2" in affiche and "C'est le moment" not in affiche and "| Dehors | 28,0 | |" in affiche
    assert "| Pièce de vie | 27,0 | de 2" in affiche and "| Chambre d'amis | 27,0 | de 2" in affiche
    assert "olet" not in affiche and {c["type"] for c in cartes(premiere)} == {"heading", "markdown"}


async def test_entite_renommee(hass, monde):
    await monter(hass, creer_entree())
    er.async_get(hass).async_update_entity(LIMITE, new_entity_id="number.maximum_maison")
    await hass.async_block_till_done()
    assert "number.maximum_maison" in json.dumps(await page(hass))


async def test_retirer_puis_remettre(hass, monde):
    entree = creer_entree()
    await monter(hass, entree)
    await configurer(hass, entree, panneau=False)
    assert not async_panel_exists(hass, tableau.URL) and tableau.URL not in hass.data[LOVELACE_DATA].dashboards
    await configurer(hass, entree, panneau=True)
    assert async_panel_exists(hass, tableau.URL)
    assert await hass.config_entries.async_reload(entree.entry_id)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert async_panel_exists(hass, tableau.URL) and "Volet sud" in textes(hass, await page(hass))
    await hass.config_entries.async_set_disabled_by(entree.entry_id, ConfigEntryDisabler.USER)
    assert not async_panel_exists(hass, tableau.URL)
    await hass.config_entries.async_set_disabled_by(entree.entry_id, None)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert async_panel_exists(hass, tableau.URL)
    await hass.config_entries.async_remove(entree.entry_id)
    assert not async_panel_exists(hass, tableau.URL)


async def test_sans_piece(hass, monde):
    await monter(hass, creer_entree([]))
    assert "Aucune pièce" in textes(hass, await page(hass))


async def test_anciennes_limites_reunies(hass, monde):
    """Depuis la 0.2.0 : la plus basse des limites devient celle de la maison, les anciennes entités disparaissent."""
    pieces = [piece("Salon", limite=26.0), piece("Chambre", [], limite=24.5)]
    entree = MockConfigEntry(domain=DOMAIN, title=TITRE, unique_id=DOMAIN, options={"meteo": METEO, "reglages": {"isolation": True, "message_fermer": False,
                                                                    "message_ouvrir": True}},
                             subentries_data=[{"subentry_type": "piece", "title": p["nom"], "unique_id": None, "data": p}
                                              for p in pieces])
    entree.add_to_hass(hass)
    cle = next(iter(entree.subentries))
    ancienne = er.async_get(hass).async_get_or_create("number", DOMAIN, cle + "_limite", config_entry=entree,
                                                      config_subentry_id=cle).entity_id
    assert await hass.config_entries.async_setup(entree.entry_id)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert entree.minor_version == 5 and entree.options["reglages"] == {"isolation": True, "limite": 24.5, "alerte_fermer": "non", "sourdine": True}
    assert all("limite" not in s.data for s in entree.subentries.values())
    assert er.async_get(hass).async_get(ancienne) is None and hass.states.get(LIMITE).state == "24.5"


async def test_heures_du_remplacement_reprises(hass, monde):
    """Depuis la 0.3.0 : les heures où un standard remplaçait une urgente deviennent celles des urgentes désactivées."""
    entree = MockConfigEntry(domain=DOMAIN, title=TITRE, unique_id=DOMAIN, minor_version=3,
                             options={"meteo": METEO, "reglages": {"discret_debut": "22:00", "jour": True, "jour_fin": "16:00"}})
    entree.add_to_hass(hass)
    ancienne = er.async_get(hass).async_get_or_create("time", DOMAIN, entree.entry_id + "_discret_debut", config_entry=entree).entity_id
    assert await hass.config_entries.async_setup(entree.entry_id)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert entree.options["reglages"] == {"sourdine": True, "sourdine_debut": "22:00", "jour": True, "jour_fin": "16:00"}
    assert er.async_get(hass).async_get(ancienne) is None


def test_reprise_des_plages():
    from custom_components.a_la_fraiche.maison import reunir_plages
    assert reunir_plages({}) == {"sourdine": True}
    assert reunir_plages({"discret": False, "jour": True, "discret_fin": "08:00"}) == {"discret": False, "sourdine": False}       # rien ne change
    assert reunir_plages({"sourdine": True, "sourdine_debut": "21:00", "discret_debut": "20:00"}) == {"sourdine": True, "sourdine_debut": "21:00"}


async def test_statut_a_cote_de_la_cloche(hass, monde):
    """Allumé : « Activées », sans horaires. Éteint : « Limitées », avec les heures, le « + » et le remplacement."""
    entree = creer_entree()
    await monter(hass, entree)
    lignes = [c for c in cartes(await page(hass)) if c["type"] == "entities"][-1]["entities"]      # la carte des notifications
    noms = [(x.get("row", x)).get("name") for x in lignes]
    assert noms.count("Activées") == noms.count("Limitées") == 2
    for x in lignes:
        nom = x.get("row", x).get("name")
        if nom in ("Activées", "Limitées"):
            assert [(c["entity"], c["state"]) for c in x["conditions"]] == [(x["row"]["entity"], "on" if nom == "Activées" else "off")]
        elif nom in ("Désactivées de", "Ajouter une plage", "Les remplacer par des standards"):
            assert x["conditions"][0]["state"] == "off"
    assert lignes[-1]["row"]["name"] == "Les remplacer par des standards" and "urgentes" in lignes[-1]["conditions"][0]["entity"]
    # L'interrupteur dit l'inverse du réglage : allumé, rien n'est limité. Au départ, les deux sont limitées.
    for x in lignes:
        if x.get("row", x).get("name") != "Activées":
            continue
        interrupteur = x["row"]["entity"]
        cle = "sourdine" if "urgentes" in interrupteur else "calme"
        assert hass.states.get(interrupteur).state == "off" and entree.runtime_data.reglage(cle) is True
        for action, etat, limite in (("turn_on", "on", False), ("turn_off", "off", True)):
            await hass.services.async_call("switch", action, {"entity_id": interrupteur}, blocking=True)
            await hass.async_block_till_done()
            assert hass.states.get(interrupteur).state == etat and entree.runtime_data.reglage(cle) is limite