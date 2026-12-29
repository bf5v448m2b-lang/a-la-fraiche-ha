"""Date et heure de retour : l'absence s'arrête seule."""
from homeassistant.components.datetime import DateTimeEntity
from homeassistant.const import EntityCategory

from .entite import EntiteMaison

PARALLEL_UPDATES = 0


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([Retour(entry.runtime_data, "absent_fin")])


class Retour(EntiteMaison, DateTimeEntity):
    _attr_entity_category = EntityCategory.CONFIG

    @property
    def native_value(self):
        return self.coordinateur.retour

    async def async_set_value(self, value):
        self.coordinateur.regler("absent_fin", value)
