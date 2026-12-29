"""Interrupteurs : pilotage réel et fonctions."""
from homeassistant.components.switch import SwitchEntity
from homeassistant.const import EntityCategory

from .entite import EntiteMaison

PARALLEL_UPDATES = 0
INTERRUPTEURS = ("pilotage_reel", "protection", "isolation", "aeration", "anticiper", "message_creneau", "matin", "refermer", "soir",
                 "soir_avant", "soir_vide", "absent", "absent_date", "calme", "sourdine", "discret", "jour")
# Ces deux réglages disent « désactiver à certaines heures » ; leur interrupteur dit l'inverse : allumé, rien n'est limité.
INVERSES = ("calme", "sourdine")


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([Interrupteur(entry.runtime_data, cle) for cle in INTERRUPTEURS])


class Interrupteur(EntiteMaison, SwitchEntity):
    def __init__(self, coordinateur, cle):
        super().__init__(coordinateur, cle)
        self.cle = cle
        if cle != "pilotage_reel":
            self._attr_entity_category = EntityCategory.CONFIG

    @property
    def is_on(self):
        return bool(self.coordinateur.reglage(self.cle)) != (self.cle in INVERSES)

    async def async_turn_on(self, **kwargs):
        self.coordinateur.regler(self.cle, self.cle not in INVERSES)

    async def async_turn_off(self, **kwargs):
        self.coordinateur.regler(self.cle, self.cle in INVERSES)
