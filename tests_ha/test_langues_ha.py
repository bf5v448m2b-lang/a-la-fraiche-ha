"""Home Assistant dans une autre langue : page, entités, notifications et assistant traduits, décisions identiques."""
import re

import pytest
from homeassistant.components import persistent_notification
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import entity_registry as er

from custom_components.a_la_fraiche import langues, tableau
from custom_components.a_la_fraiche.const import DOMAIN

from .test_pilotage_ha import DEHORS, a_paris, nuit_fraiche, vivre
from .conftest import METEO, creer_entree, monter, passer

NOMS = {"en": "Cool Spell", "de": "Sommerfrische", "nl": "In de koelte", "it": "Frescura", "es": "A la fresca", "pl": "Chłodek"}


def textes(donnees, champ=None):
    if isinstance(donnees, dict):
        return [t for c, v in donnees.items() for t in textes(v, c)]
    if isinstance(donnees, list):
        return [t for v in donnees for t in textes(v, champ)]
    return [donnees] if champ in langues.CHAMPS_PAGE and isinstance(donnees, str) else []


def valeurs(donnees):
    """Les valeurs seules : les clés des attributs ont leur propre traduction."""
    return [valeurs(v) for v in donnees.values()] if isinstance(donnees, dict) else [valeurs(v) for v in donnees] if isinstance(donnees, list) \
        else donnees


@pytest.mark.parametrize("langue", NOMS)
async def test_maison_dans_une_autre_langue(hass, monde, freezer, langue):
    hass.config.language = langue
    entree = creer_entree(reglages={"pilotage_reel": True, "soir": True, "matin": True}, notification="notify.mobile_app_exemple")
    c = await monter(hass, entree)
    await passer(hass, freezer, c)
    assert len(monde.fermer) == 1                    # la décision ne dépend pas de la langue
    page = tableau.configuration(hass, entree)
    assert page["title"] == NOMS[langue]
    for t in textes(page):                           # hors des valeurs Jinja et du nom des volets
        net = re.sub(r"\{[{%].*?[}%]\}", "", t).replace("Volet sud", "")
        assert not re.search(r"\b(volets?|pièces?|heures?|vous|soir|zone vie)\b", net, re.I), t
    for etat in hass.states.async_all():
        if etat.entity_id.split(".")[0] in ("sensor", "binary_sensor") and "a_la_fraiche" in str(er.async_get(hass).async_get(etat.entity_id)):
            assert not re.search(r"\b(volets?|pièces?|vous|le soleil)\b", str(valeurs(dict(etat.attributes))).replace("Volet sud", ""), re.I), (etat.entity_id, etat.attributes)
    assert c.memoire["journal"][0].split("·")[1].strip().startswith("A fermé")             # la mémoire, elle, reste en français


async def test_notification_en_allemand(hass, monde, freezer):
    hass.config.language = "de"
    monde.courbe = nuit_fraiche
    freezer.move_to(a_paris(15, 20, 30))
    monde.thermometre(26.0)
    c = await monter(hass, creer_entree(notification="notify.mobile_app_exemple", thermometre=DEHORS))
    await vivre(hass, freezer, monde, c, a_paris(15, 20, 30), a_paris(15, 21), nuit_fraiche)
    assert len(monde.messages) == 1 and monde.messages[0].data["title"] == "Sommerfrische"
    message = monde.messages[0].data["message"]
    assert message.startswith("Heute Nacht: Öffne die Fenster um 1:") and not re.search(r"\d h\b| :|ouvr", message), message
    affichees = persistent_notification._async_get_or_create_notifications(hass)
    assert [n["message"] for n in affichees.values() if n["title"] == "Sommerfrische"] == [message]


async def test_assistant_en_anglais(hass, monde):
    hass.config.language = "en-GB"
    r = await hass.config_entries.flow.async_init(DOMAIN, context={"source": "user"})
    r = await hass.config_entries.flow.async_configure(r["flow_id"], {"meteo": METEO, "limite": 25, "panneau": True})
    r = await hass.config_entries.flow.async_configure(r["flow_id"], {
        "message_creneau": True, "heure_annonce": "21:00:00", "alerte_ouvrir": "urgente", "alerte_fermer": "urgente",
        "calme": False, "sourdine": False, "discret": True})
    assert r["type"] is FlowResultType.CREATE_ENTRY and r["title"] == "Cool Spell"
    await hass.async_block_till_done(wait_background_tasks=True)
