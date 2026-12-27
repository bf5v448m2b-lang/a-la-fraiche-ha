"""Pièces de Home Assistant : chaque pièce de l'intégration est rangée dans la bonne, et le choix reste modifiable."""
from homeassistant.helpers import area_registry as ar, device_registry as dr, entity_registry as er

from . import maison
from .const import DOMAIN, DOMAINE_REDOUX


def _appareil(hass, domaine, entree_id, cle):
    return dr.async_get(hass).async_get_device_by_identifier((domaine, cle), entree_id)


def _du_thermometre(hass, thermometre):
    entite = er.async_get(hass).async_get(thermometre) if thermometre else None
    if entite is None:
        return None
    appareil = dr.async_get(hass).async_get(entite.device_id) if entite.device_id else None
    return entite.area_id or (appareil.area_id if appareil else None)


def proposer(hass, nom, thermometre=None, cle_redoux=None):
    """Pièce de Home Assistant à associer : celle choisie dans Redoux, sinon du même nom, sinon celle du thermomètre."""
    pieces = {a.id: a.name for a in ar.async_get(hass).async_list_areas()}
    if cle_redoux:
        for entree in hass.config_entries.async_entries(DOMAINE_REDOUX):
            appareil = _appareil(hass, DOMAINE_REDOUX, entree.entry_id, "%s_%s" % (entree.entry_id, cle_redoux))
            if appareil is not None and appareil.area_id in pieces:
                return appareil.area_id
    trouvee = maison.piece_du_meme_nom(nom, pieces) or _du_thermometre(hass, thermometre)
    return trouvee if trouvee in pieces else None


def actuelle(hass, entree, sous_entree_id):
    """Celle de l'appareil : elle a pu être changée depuis la page de l'appareil."""
    appareil = _appareil(hass, DOMAIN, entree.entry_id, sous_entree_id)
    return appareil.area_id if appareil else entree.subentries[sous_entree_id].data.get("zone_ha")


def ranger(hass, entree, sous_entree_id, zone):
    """Choix fait dans la configuration : l'appareil de la pièce suit."""
    appareil = _appareil(hass, DOMAIN, entree.entry_id, sous_entree_id)
    if appareil is not None and appareil.area_id != zone:
        dr.async_get(hass).async_update_device(appareil.id, area_id=zone)


def nouvelles(hass, entree):
    """{pièce: pièce de Home Assistant} pour les seules pièces sans appareil : un appareil existant n'est jamais déplacé."""
    connues = {a.id for a in ar.async_get(hass).async_list_areas()}
    a_ranger = {}
    for cle, p in maison.pieces_entree(entree).items():
        if _appareil(hass, DOMAIN, entree.entry_id, cle) is None:
            zone = p["zone_ha"] if "zone_ha" in p else proposer(hass, p["nom"], p.get("thermometre"))
            if zone in connues:
                a_ranger[cle] = zone
    return a_ranger
