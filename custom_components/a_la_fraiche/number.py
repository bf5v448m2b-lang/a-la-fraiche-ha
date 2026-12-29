"""Température à ne pas dépasser, la même pour toute la maison, et décalage de la fermeture du soir."""
from homeassistant.components.number import NumberDeviceClass, NumberEntity, NumberMode
from homeassistant.const import EntityCategory, UnitOfTemperature, UnitOfTime

from .const import LIMITE_MAX, LIMITE_MIN
from .entite import EntiteMaison

PARALLEL_UPDATES = 0


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([Limite(entry.runtime_data, "limite"), Decalage(entry.runtime_data, "soir_apres")])


class Limite(EntiteMaison, NumberEntity):
    _attr_device_class = NumberDeviceClass.TEMPERATURE
    _attr_entity_category = EntityCategory.CONFIG
    _attr_native_unit_of_measurement = UnitOfTemperature.CELSIUS
    _attr_native_min_value = LIMITE_MIN
    _attr_native_max_value = LIMITE_MAX
    _attr_native_step = 0.5
    _attr_mode = NumberMode.BOX

    @property
    def native_value(self):
        return self.coordinateur.limite

    async def async_set_native_value(self, value):
        self.coordinateur.regler("limite", float(value))


class Decalage(EntiteMaison, NumberEntity):
    """Minutes entre le coucher du soleil et la fermeture du soir ; l'interrupteur « soir_avant » dit dans quel sens."""

    _attr_entity_category = EntityCategory.CONFIG
    _attr_native_unit_of_measurement = UnitOfTime.MINUTES
    _attr_native_min_value = 0
    _attr_native_max_value = 120
    _attr_native_step = 5
    _attr_mode = NumberMode.BOX

    @property
    def native_value(self):
        return int(self.coordinateur.reglage("soir_apres"))

    async def async_set_native_value(self, value):
        self.coordinateur.regler("soir_apres", int(value))
