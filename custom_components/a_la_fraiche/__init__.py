"""À la fraîche : garde la maison fraîche en fermant les volets seulement quand le soleil serait de trop."""
from homeassistant.helpers import device_registry as dr, entity_registry as er
from homeassistant.helpers.storage import Store

from . import langues, maison, pieces_ha, tableau
from .const import CLE_REGLAGES, DOMAIN, PLATEFORMES, TITRE, VERSION_MEMOIRE
from .coordinateur import Coordinateur


async def async_migrate_entry(hass, entry):
    """1.2 : une seule température à ne pas dépasser, la plus basse des anciennes. 1.3 : une alerte se choisit en une fois.
    1.4 : le remplacement des urgentes par des standards n'a plus ses propres heures."""
    if entry.version > 1:
        return False
    if entry.minor_version < 2:
        pieces = [s for s in entry.subentries.values() if "limite" in s.data]
        options = dict(entry.options)
        if pieces:
            options[CLE_REGLAGES] = dict({"limite": min(s.data["limite"] for s in pieces)}, **(options.get(CLE_REGLAGES) or {}))
        for s in pieces:
            hass.config_entries.async_update_subentry(entry, s, data={c: v for c, v in s.data.items() if c != "limite"})
            ancienne = er.async_get(hass).async_get_entity_id("number", DOMAIN, s.subentry_id + "_limite")
            if ancienne:
                er.async_get(hass).async_remove(ancienne)
        hass.config_entries.async_update_entry(entry, options=options, minor_version=2)
    if entry.minor_version < 3:
        reglages = dict(entry.options.get(CLE_REGLAGES) or {})
        for famille in ("ouvrir", "fermer"):
            if reglages.pop("message_" + famille, True) is False:
                reglages["alerte_" + famille] = "non"
            ancienne = er.async_get(hass).async_get_entity_id("switch", DOMAIN, "%s_message_%s" % (entry.entry_id, famille))
            if ancienne:
                er.async_get(hass).async_remove(ancienne)
        hass.config_entries.async_update_entry(entry, options=dict(entry.options, **{CLE_REGLAGES: reglages}), minor_version=3)
    if entry.minor_version < 4:
        hass.config_entries.async_update_entry(entry, options=dict(entry.options, **{
            CLE_REGLAGES: maison.reunir_plages(entry.options.get(CLE_REGLAGES) or {})}), minor_version=4)
    if entry.minor_version < 5:                      # les deux heures du remplacement n'existent plus
        hass.config_entries.async_update_entry(entry, minor_version=5)
        for bord in ("debut", "fin"):
            ancienne = er.async_get(hass).async_get_entity_id("time", DOMAIN, "%s_discret_%s" % (entry.entry_id, bord))
            if ancienne:
                er.async_get(hass).async_remove(ancienne)
    return True


async def async_setup_entry(hass, entry):
    traduire = await langues.preparer(hass, DOMAIN)
    coordinateur = entry.runtime_data = Coordinateur(hass, entry)
    # L'appareil « maison » d'abord : ceux des pièces s'y rattachent.
    coordinateur.appareil = dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id, identifiers={(DOMAIN, entry.entry_id)}, name=traduire(TITRE),
        entry_type=dr.DeviceEntryType.SERVICE).id
    a_ranger = pieces_ha.nouvelles(hass, entry)
    entry.async_on_unload(coordinateur.async_arreter)
    await coordinateur.async_demarrer()
    await hass.config_entries.async_forward_entry_setups(entry, PLATEFORMES)
    for piece, zone in a_ranger.items():             # après la création des entités : leur identifiant ne répète pas la pièce
        pieces_ha.ranger(hass, entry, piece, zone)
    tableau.inscrire(hass, entry)
    entry.async_on_unload(entry.add_update_listener(_sur_modification))
    return True


async def _sur_modification(hass, entry):
    """Un réglage : rien à recharger. Une pièce, une fenêtre ou la météo : rechargement."""
    if maison.signature(entry) == entry.runtime_data.signature:
        entry.runtime_data.sur_reglage()
    else:
        await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass, entry):
    dechargee = await hass.config_entries.async_unload_platforms(entry, PLATEFORMES)
    if dechargee and entry.disabled_by is not None:      # simple rechargement : la page reste sous les yeux
        tableau.retirer(hass)
    return dechargee


async def async_remove_entry(hass, entry):
    """L'intégration est retirée : sa mémoire et sa page aussi."""
    tableau.retirer(hass)
    await Store(hass, VERSION_MEMOIRE, DOMAIN).async_remove()
