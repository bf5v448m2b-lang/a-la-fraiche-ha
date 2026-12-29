"""Base des entités : rattachement à la maison ou à une pièce, mise à jour après chaque passage."""
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.entity import Entity
from homeassistant.util import dt as dt_util

from . import aeration, langues
from .const import DOMAIN, TITRE


class EntiteMaison(Entity):
    _attr_has_entity_name = True
    _attr_should_poll = False

    def __init_subclass__(cls, **details):
        """Les attributs, écrits en français, sont publiés dans la langue de Home Assistant."""
        super().__init_subclass__(**details)
        attributs = cls.__dict__.get("extra_state_attributes")
        if isinstance(attributs, property):
            cls.extra_state_attributes = property(lambda self: self.traduire.tout(attributs.fget(self)))

    def __init__(self, coordinateur, cle):
        self.coordinateur = coordinateur
        self.traduire = langues.de(coordinateur.hass, DOMAIN)
        identifiant = coordinateur.entry.entry_id
        self._attr_translation_key = cle
        self._attr_unique_id = "%s_%s" % (identifiant, cle)
        self._attr_device_info = DeviceInfo(identifiers={(DOMAIN, identifiant)}, name=self.traduire(TITRE), entry_type=DeviceEntryType.SERVICE)

    async def async_added_to_hass(self):
        self.async_on_remove(self.coordinateur.abonner(self.async_write_ha_state))


class EntiteAeration(EntiteMaison):
    """Entité du créneau d'aération de la maison, avec ses détails en attributs."""

    _unrecorded_attributes = frozenset({"par_piece", "explication", "intemperie", "anticipation", "dehors", "dehors_meteo"})

    @property
    def creneau(self):
        creneau = self.coordinateur.memoire["aerer"]["creneau"]
        return creneau if creneau and not creneau["finie"] and creneau["debut"] is not None else None

    @property
    def extra_state_attributes(self):
        c, tz = self.coordinateur, dt_util.get_default_time_zone()
        if c.vue is None:
            return None
        creneau, plan, noms = self.creneau, c.vue["maison"] or {}, {p: d["nom"] for p, d in c.pieces.items()}
        if c.vue.get("clim"):
            plan = {}
        utile = creneau is not None and plan.get("debut") is not None
        detail = {}
        for piece, p in (plan.get("plans") or {}).items():
            if p["debut"] is None:
                detail[noms[piece]] = aeration.RAISONS_PIECE.get(p["raison"], "")
            else:
                h = c.vue["h"]
                detail[noms[piece]] = "de %s à %s, jusqu'à %s de moins fenêtres ouvertes" % (
                    aeration.dire_heure(h + p["debut"] * 3600, tz), aeration.dire_heure(h + p["fin"] * 3600, tz),
                    aeration.dire_gain(p["gain"]))
        dehors, par_meteo = aeration.dehors_affiche(c.vue)
        return {"dehors": None if dehors is None else round(dehors, 1), "dehors_meteo": par_meteo,
                "anticipation": aeration.anticipation(creneau, c.vue["h"], tz), "gain": round(plan["gain"], 1) if utile else None, "piece": noms.get(plan["piece"]) if utile else None,
                "minimum_dehors": round(plan["plus_frais"], 1) if utile else None, "par_piece": detail,
                "intemperie": aeration.intemperie(c.vue["points"], creneau["debut"], creneau["fin"], tz) if creneau else "",
                "explication": aeration.explication(c.memoire["aerer"], c.vue, tz, noms)}


class EntitePiece(EntiteMaison):
    def __init__(self, coordinateur, piece, cle):
        super().__init__(coordinateur, cle)
        self.piece = piece
        self._attr_unique_id = "%s_%s" % (piece, cle)
        self._attr_device_info = DeviceInfo(identifiers={(DOMAIN, piece)}, name=coordinateur.pieces[piece]["nom"],
                                            entry_type=DeviceEntryType.SERVICE,
                                            via_device_id=coordinateur.appareil)

    @property
    def resultat(self):
        return self.coordinateur.resultats.get(self.piece) or {}


def ajouter_par_piece(entry, ajouter, fabrique):
    """Une entité par pièce, rattachée à la sous-entrée de la pièce."""
    for piece in entry.runtime_data.pieces:
        ajouter([fabrique(entry.runtime_data, piece)], config_subentry_id=piece)
