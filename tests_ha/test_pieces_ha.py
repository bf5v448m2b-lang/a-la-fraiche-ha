"""Pièces rangées d'office dans la pièce de Home Assistant qui convient, choix modifiable dans la configuration."""
from homeassistant.config_entries import SOURCE_USER
from homeassistant.helpers import area_registry as ar, device_registry as dr, entity_registry as er

from custom_components.a_la_fraiche import maison
from custom_components.a_la_fraiche.const import DOMAIN

from .conftest import METEO, THERMOMETRE, creer_entree, monter, piece
from .test_flux import BAIE, SALON, modifier, ouvrir, redoux, suggestions, suite, suite_piece


def zones(hass, *noms):
    return [ar.async_get(hass).async_create(n).id for n in noms]


def zone_de(hass, entree, rang=0):
    cle = list(entree.subentries)[rang]
    return dr.async_get(hass).async_get_device_by_identifier((DOMAIN, cle), entree.entry_id).area_id


def thermometre_dans(hass, zone):
    etat = hass.states.get(THERMOMETRE)
    hass.states.async_remove(THERMOMETRE)
    entite = er.async_get(hass).async_get_or_create("sensor", "exemple", "t", suggested_object_id=THERMOMETRE.split(".")[1])
    assert entite.entity_id == THERMOMETRE
    er.async_get(hass).async_update_entity(THERMOMETRE, area_id=zone)
    hass.states.async_set(THERMOMETRE, etat.state, etat.attributes)


def test_meme_nom():
    pieces = {"a": "Chambre 1", "b": "Chambre 2", "c": "Pièce de vie", "d": "Bureau", "e": "bureau"}
    assert maison.piece_du_meme_nom("chambre_1", pieces) == "a" and maison.piece_du_meme_nom("PIECE DE VIE", pieces) == "c"
    assert maison.piece_du_meme_nom("Chambre", pieces) is None               # rien d'approchant
    assert maison.piece_du_meme_nom("Bureau", pieces) is None                # deux candidates
    assert maison.piece_du_meme_nom("", {"a": ""}) is None


async def test_rangee_par_nom_puis_thermometre_sans_deplacer(hass, monde):
    cuisine, salon, grenier = zones(hass, "Cuisine", "Salon", "Grenier")
    thermometre_dans(hass, salon)
    entree = creer_entree([piece("cuisine", []), piece("Pièce de vie", []), piece("Cave", [], thermometre=None),
                           piece("Salon", [], zone_ha=None)])
    await monter(hass, entree)
    assert [zone_de(hass, entree, i) for i in range(4)] == [cuisine, salon, None, None]   # le choix « aucune » est respecté
    assert hass.states.get("sensor.cuisine_maximum_prevu") is not None              # noms des entités inchangés
    appareil = dr.async_get(hass).async_get_device_by_identifier((DOMAIN, next(iter(entree.subentries))), entree.entry_id)
    assert appareil.via_device_id == entree.runtime_data.appareil
    dr.async_get(hass).async_update_device(appareil.id, area_id=grenier)
    assert await hass.config_entries.async_reload(entree.entry_id)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert zone_de(hass, entree) == grenier


async def test_ajout_puis_changement_dans_la_configuration(hass, monde):
    salon, veranda = zones(hass, "Salon", "Véranda")
    entree = creer_entree([])
    await monter(hass, entree)
    r = await hass.config_entries.subentries.async_init((entree.entry_id, "piece"), context={"source": SOURCE_USER})
    await suite_piece(hass, await suite_piece(hass, r, SALON), BAIE)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert zone_de(hass, entree) == salon
    r = await modifier(hass, entree, "piece")
    assert suggestions(r)["zone_ha"] == salon
    r = await suite_piece(hass, r, dict(SALON, zone_ha=veranda))
    assert r["reason"] == "reconfigure_successful"
    await hass.async_block_till_done(wait_background_tasks=True)
    assert zone_de(hass, entree) == veranda
    r = await modifier(hass, entree, "piece")
    assert suggestions(r)["zone_ha"] == veranda
    await suite_piece(hass, r, SALON)                                        # champ vidé : plus de pièce, et elle ne revient pas
    assert await hass.config_entries.async_reload(entree.entry_id)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert zone_de(hass, entree) is None


async def test_reprise_suit_redoux(hass, monde):
    salon, bureau, etage = zones(hass, "Salon", "Bureau", "Étage")
    thermometre_dans(hass, salon)
    chez_redoux = redoux(hass)
    sous = {s.unique_id: i for i, s in chez_redoux.subentries.items()}
    appareil = dr.async_get(hass).async_get_or_create(
        config_entry_id=chez_redoux.entry_id, config_subentry_id=sous["bureau"],
        identifiers={("chauffage_predictif", chez_redoux.entry_id + "_bureau")})
    dr.async_get(hass).async_update_device(appareil.id, area_id=etage)
    r = await suite(hass, await ouvrir(hass), {"meteo": METEO})
    r = await suite(hass, r, {"pieces": ["sejour", "bureau"]})
    assert suggestions(r)["zone_ha"] == salon                                # aucune pièce « Séjour » : celle du thermomètre
    r = await suite(hass, r, {"surface": 30, "inertie": "lourde", "zone_ha": salon})
    assert suggestions(r)["zone_ha"] == etage                                # le choix fait dans Redoux passe avant le nom
    r = await suite(hass, r, {"surface": 10, "inertie": "lourde", "zone_ha": bureau})
    await hass.async_block_till_done(wait_background_tasks=True)
    assert [zone_de(hass, r["result"], i) for i in (0, 1)] == [salon, bureau]
