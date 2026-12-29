"""Banc des tests dans Home Assistant : une maison fictive, une météo réglable, des volets qui enregistrent leurs ordres."""
import copy
import datetime as dt
import os
import re
import sys
from unittest.mock import patch

import pytest

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if RACINE not in sys.path:
    sys.path.insert(0, RACINE)

from homeassistant.core import SupportsResponse  # noqa: E402
from pytest_homeassistant_custom_component.common import MockConfigEntry, async_mock_service  # noqa: E402

from custom_components.a_la_fraiche import langues  # noqa: E402
from custom_components.a_la_fraiche.const import DOMAIN, TITRE  # noqa: E402

UTC = dt.timezone.utc
METEO = "weather.exemple"
SUD, NORD, OUEST = "cover.exemple_sud", "cover.exemple_nord", "cover.exemple_ouest"
THERMOMETRE = "sensor.exemple_salon"
PYSCRIPT = "pyscript.chauffage_volets"
REEL = "switch.a_la_fraiche_pilotage_reel"
ETAT = "sensor.a_la_fraiche_etat"
MIDI = dt.datetime(2043, 7, 15, 11, 0, tzinfo=UTC)          # 13 h à Paris : le soleil est sur la façade sud
SOLEIL_PASSE = dt.datetime(2043, 7, 15, 17, 0, tzinfo=UTC)  # 19 h : il l'a quittée


@pytest.fixture(autouse=True)
def activer_integrations_personnalisees(enable_custom_integrations):
    yield


MOTS_FRANCAIS = re.compile(r"[àâçèêëîïôùûœ]|\b(le|la|les|des|une?|du|est|sont|pas|vous|votre|pour|dans|volets?|pièces?|jour|soir|heures?)\b", re.I)


@pytest.fixture(autouse=True)
def tout_se_traduit(monkeypatch):
    """Chaque texte affiché pendant un test français passe aussi par l'allemand : aucun morceau ne doit rester en français."""
    temoin = langues.charger("de")
    for nom in ("__call__", "tout", "page"):
        def doubler(d, original=getattr(langues.Traducteur, nom)):
            def appel(self, donnees, *autres):
                if self is not temoin and not self.actif:
                    original(temoin, copy.deepcopy(donnees), *autres)
                return original(self, donnees, *autres)
            return appel
        monkeypatch.setattr(langues.Traducteur, nom, doubler(nom))
    yield
    noms = {"Volet sud", "Volet nord", "Volet ouest", "ièce de vie"}
    restes = [m for m in temoin.manques if MOTS_FRANCAIS.search(m) and not any([n in m for n in noms])]
    assert not restes, restes[:10]


@pytest.fixture(autouse=True)
def sans_interface_web():
    """Le paquet de l'interface n'est pas installé dans l'environnement d'essai ; la page du bandeau, elle, est bien inscrite."""
    with patch("homeassistant.components.frontend.async_setup", return_value=True):
        yield


@pytest.fixture(autouse=True)
async def lieu(hass, freezer):
    """Lieu fictif, heure figée, Home Assistant en français (les noms des entités en dépendent)."""
    freezer.move_to(MIDI)
    hass.config.language = "fr"
    await hass.config.async_set_time_zone("Europe/Paris")
    hass.config.latitude, hass.config.longitude = 47.0, 0.0


@pytest.fixture
def monde(hass, freezer):
    """Météo caniculaire par défaut (`monde.degres`), volets ouverts, thermomètre à 24 °C."""
    m = type("Meteo", (), {"degres": 29.0, "heures": 48, "panne": False, "lectures": 0, "courbe": None})()

    async def previsions(appel):
        m.lectures += 1
        if m.panne:
            raise RuntimeError("panne simulée")
        debut = dt.datetime.now(UTC).replace(minute=0, second=0, microsecond=0)
        return {appel.data["entity_id"]: {"forecast": [
            {"datetime": (debut + dt.timedelta(hours=i)).isoformat(), "condition": "sunny",
             "temperature": m.courbe(debut + dt.timedelta(hours=i)) if m.courbe else m.degres}
            for i in range(m.heures)]}}
    hass.services.async_register("weather", "get_forecasts", previsions, supports_response=SupportsResponse.ONLY)
    hass.states.async_set(METEO, "sunny", {"supported_features": 2, "temperature_unit": "°C"})
    m.fermer = async_mock_service(hass, "cover", "close_cover")
    m.ouvrir = async_mock_service(hass, "cover", "open_cover")
    m.messages, m.effacements = [], []

    async def notifier(appel):
        (m.effacements if appel.data["message"] == "clear_notification" else m.messages).append(appel)
        assert appel.data["data"]["tag"] == "a_la_fraiche_aeration"
    hass.services.async_register("notify", "mobile_app_exemple", notifier)

    def volet(entite, etat, classe="shutter", capacites=3):
        hass.states.async_set(entite, etat, {"device_class": classe, "supported_features": capacites,
                                             "friendly_name": "Volet " + entite.rsplit("_", 1)[1]})

    def thermometre(valeur, entite=THERMOMETRE):
        hass.states.async_set(entite, str(valeur), {"device_class": "temperature", "unit_of_measurement": "°C"}, force_update=True)
    m.volet, m.thermometre = volet, thermometre
    for e in (SUD, NORD, OUEST):
        volet(e, "open")
    thermometre(24.0)
    return m


def fenetre(volet=SUD, orientation=180.0, surface=4.0, piloter=True, **autres):
    return dict({"surface": surface, "orientation": orientation, "inclinaison": 90, "volet": volet, "piloter": piloter}, **autres)


def piece(nom="Salon", fenetres=None, **autres):
    return dict({"nom": nom, "thermometre": THERMOMETRE, "surface": 20.0, "inertie": "moyenne",
                 "fenetres": [fenetre()] if fenetres is None else fenetres}, **autres)


def creer_entree(pieces=None, reglages=None, **options):
    pieces = [piece()] if pieces is None else pieces
    return MockConfigEntry(domain=DOMAIN, title=TITRE, data={}, unique_id=DOMAIN, minor_version=5,
                           options=dict({"meteo": METEO, "reglages": reglages or {}}, **options),
                           subentries_data=[{"subentry_type": "piece", "title": p["nom"], "unique_id": None, "data": p}
                                            for p in pieces])


async def monter(hass, entree):
    entree.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entree.entry_id)
    await hass.async_block_till_done(wait_background_tasks=True)
    return entree.runtime_data


async def passer(hass, freezer, coordinateur, moment=None, secondes=0):
    """Avance l'horloge (sans déclencher les minuteries) puis fait un passage."""
    if moment is not None:
        freezer.move_to(moment)
    elif secondes:
        freezer.tick(secondes)
    await coordinateur.async_passage()
    await hass.async_block_till_done(wait_background_tasks=True)
