"""Listes : priorité (lumière, équilibre ou fraîcheur) et alertes (aucune, normale, urgente)."""
from homeassistant.components.select import SelectEntity
from homeassistant.const import EntityCategory

from . import coeur
from .const import ALERTES
from .entite import EntiteMaison

PARALLEL_UPDATES = 0


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([Liste(entry.runtime_data, "priorite", coeur.PRIORITES), Liste(entry.runtime_data, "alerte_ouvrir", ALERTES),
                        Liste(entry.runtime_data, "alerte_fermer", ALERTES)])


class Liste(EntiteMaison, SelectEntity):
    _attr_entity_category = EntityCategory.CONFIG

    def __init__(self, coordinateur, cle, choix):
        super().__init__(coordinateur, cle)
        self.cle = cle
        self._attr_options = list(choix)

    @property
    def current_option(self):
        return self.coordinateur.reglage(self.cle)

    async def async_select_option(self, option):
        self.coordinateur.regler(self.cle, option)
