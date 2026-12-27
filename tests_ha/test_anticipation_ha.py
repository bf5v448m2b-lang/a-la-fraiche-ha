"""Voir venir la chaleur dans Home Assistant : prévisions journalières, interrupteur, première page, thermomètre extérieur muet."""
import datetime as dt
from zoneinfo import ZoneInfo

from homeassistant.core import SupportsResponse
from homeassistant.util import dt as dt_util

from custom_components.a_la_fraiche import meteo

from .conftest import METEO, creer_entree, fenetre, monter, passer, piece
from .test_tableau import page, textes

MOMENT = "binary_sensor.a_la_fraiche_c_est_le_moment_d_aerer"
SOIR = dt.datetime(2043, 5, 11, 19, 0, tzinfo=dt.UTC)
DEHORS = "sensor.exemple_dehors"


def semaine(hass, jours=True, panne=False):
    """17 °C pendant quatre jours, puis 30 °C. Prévisions horaires sur 48 heures, journalières au-delà."""
    async def previsions(appel):
        maintenant = dt_util.utcnow().replace(minute=0, second=0, microsecond=0)
        if appel.data["type"] == "daily":
            if panne:
                raise RuntimeError("panne simulée")
            minuit = maintenant.replace(hour=0)
            liste = [{"datetime": (minuit + dt.timedelta(days=j)).isoformat(), "condition": "sunny", "temperature": 22.0 if j < 4 else 36.0,
                      "templow": 11.0 if j < 4 else 24.0} for j in range(9)]
        else:
            liste = [{"datetime": (maintenant + dt.timedelta(hours=i)).isoformat(), "condition": "sunny",
                      "temperature": 17.0 + 5 * (8 <= (maintenant.hour + i) % 24 < 20) - 4 * ((maintenant.hour + i) % 24 < 6)} for i in range(48)]
        return {METEO: {"forecast": liste}}
    hass.services.async_register("weather", "get_forecasts", previsions, supports_response=SupportsResponse.ONLY)
    hass.states.async_set(METEO, "sunny", {"supported_features": 3 if jours else 2, "temperature_unit": "°C", "temperature": 17.0})


async def installer(hass, monde, freezer, **k):
    freezer.move_to(SOIR)
    semaine(hass, **k)
    monde.thermometre(22.8)
    lourde = piece("Salon", [fenetre(surface=1.0)], surface=30.0, inertie="lourde")
    return await monter(hass, creer_entree([lourde], thermometre=DEHORS))


async def test_canicule_dans_quelques_jours(hass, monde, freezer):
    c = await installer(hass, monde, freezer)
    vue = c.vue["maison"]
    assert (vue["anticipe"] or vue["attente"])["h"] > 48
    affiche = textes(hass, await page(hass))
    assert "sans aérer, la maison dépasserait 25 °C" in affiche and ("en prévision de la chaleur" in affiche or "Chaleur en vue" in affiche)
    assert "7 jours au lieu de 48 heures" in affiche
    interrupteur = "switch.a_la_fraiche_anticiper_les_fortes_chaleurs"
    assert hass.states.get(interrupteur).state == "on"
    await hass.services.async_call("switch", "turn_off", {"entity_id": interrupteur}, blocking=True)
    await hass.async_block_till_done(wait_background_tasks=True)
    vue = c.vue["maison"]
    assert vue["anticipe"] is None and vue["attente"] is None and vue["raison"] == "inutile"
    assert "dépasserait" not in textes(hass, await page(hass))


async def test_sans_previsions_journalieres(hass, monde, freezer):
    for k in ({"jours": False}, {"panne": True}):
        semaine(hass, **k)
        freezer.move_to(SOIR)
        points = await meteo.lire_previsions(hass, METEO)
        loin = await meteo.lire_loin(hass, METEO, points, SOIR.timestamp())
        assert len(points) == 48 and loin == [p[:3] for p in points if p[0] - SOIR.timestamp() > 36 * 3600]


async def test_jours_bien_dates(hass):
    """Selon les météos, un jour est écrit minuit universel, minuit d'ici en heure universelle, ou midi."""
    paris = ZoneInfo("Europe/Paris")
    for texte in ("2043-07-15T00:00:00+00:00", "2043-07-14T22:00:00+00:00", "2043-07-15T11:00:00+00:00", "2043-07-15"):
        points = meteo.points_du_jour({"datetime": texte + ("T00:00:00" if len(texte) == 10 else ""), "temperature": 30, "templow": 18}, "°C", paris)
        assert [(dt.datetime.fromtimestamp(p[0], paris).strftime("%d %H"), p[1]) for p in points] == [("15 06", 18), ("15 16", 30)], texte
    assert meteo.points_du_jour({"datetime": "2043-07-15T00:00:00+00:00", "temperature": 30}, "°C", paris)[0][1] == 20
    assert meteo.points_du_jour({"datetime": "?", "temperature": 30}, "°C", paris) == []


async def test_thermometre_exterieur_muet(hass, monde, freezer):
    """La page montre alors la température de la météo, et le dit."""
    c = await installer(hass, monde, freezer)
    assert "| Dehors (météo) | 17,0 | |" in textes(hass, await page(hass))
    monde.thermometre(15.5, DEHORS)
    await passer(hass, freezer, c)
    assert "| Dehors | 15,5 | |" in textes(hass, await page(hass))
    hass.states.async_set(DEHORS, "unavailable")
    await passer(hass, freezer, c, secondes=300)
    assert "| Dehors (météo) | 17,0 | |" in textes(hass, await page(hass))
    assert hass.states.get(MOMENT).attributes["dehors_meteo"] is True
