"""Matin, soir et absence dans Home Assistant : interrupteurs, ordres, personnes suivies, écran des choix."""
import datetime as dt

import pytest
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers import entity_registry as er

from custom_components.a_la_fraiche import maison, tableau
from custom_components.a_la_fraiche.const import DOMAIN

from .conftest import ETAT, SUD, UTC, creer_entree, fenetre, monter, passer, piece

# Un hiver doux à midi couvert : la protection solaire n'a rien à dire, seules les trois fonctions agissent.
MATIN = dt.datetime(2043, 1, 15, 8, 30, tzinfo=UTC)         # 9 h 30 à Paris, soleil levé
SOIR = dt.datetime(2043, 1, 15, 17, 30, tzinfo=UTC)         # le soleil s'est couché vers 17 h 40 locales
REGLAGES = {"pilotage_reel": True, "protection": False}
ABSENT = "switch.a_la_fraiche_je_suis_absent"
PERSONNE = "person.exemple"


def cibles(appels):
    return [a.data["entity_id"] for a in appels]


async def test_matin_et_soir(hass, monde, freezer):
    freezer.move_to(MATIN)
    monde.degres = 8.0
    monde.volet(SUD, "closed")
    c = await monter(hass, creer_entree(reglages=dict(REGLAGES, matin=True, soir=True)))
    assert cibles(monde.ouvrir) == [SUD] and monde.fermer == []
    assert "ouverture du matin" in c.memoire["journal"][0] and "A ouvert" in c.memoire["journal"][0]
    freezer.tick(60)
    monde.volet(SUD, "open")
    await hass.async_block_till_done(wait_background_tasks=True)
    await passer(hass, freezer, c, SOIR)
    assert cibles(monde.fermer) == [SUD] and "fermeture du soir" in c.memoire["journal"][0]


async def test_eteint_par_defaut(hass, monde, freezer):
    freezer.move_to(MATIN)
    monde.volet(SUD, "closed")
    c = await monter(hass, creer_entree(reglages=REGLAGES))
    await passer(hass, freezer, c, SOIR)
    assert monde.ouvrir == [] and monde.fermer == []
    assert "Aucune fonction des volets" in hass.states.get(ETAT).attributes["sans_commande"][0]


async def test_absence_par_interrupteur_et_volet_laisse_ouvert(hass, monde, freezer):
    freezer.move_to(MATIN)
    c = await monter(hass, creer_entree(reglages=REGLAGES))
    await hass.services.async_call("switch", "turn_on", {"entity_id": ABSENT}, blocking=True)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert cibles(monde.fermer) == [SUD] and hass.states.get(ETAT).attributes["absent"] is True
    assert c.absent


async def test_volet_a_ne_pas_fermer(hass, monde, freezer):
    freezer.move_to(MATIN)
    await monter(hass, creer_entree(reglages=dict(REGLAGES, absent=True), volets_connus=[SUD], zone_absent=[], zone_vie=[SUD]))
    assert monde.fermer == []


async def test_absence_par_les_personnes(hass, monde, freezer):
    freezer.move_to(MATIN)
    hass.states.async_set(PERSONNE, "home")
    c = await monter(hass, creer_entree(reglages=REGLAGES, personnes=[PERSONNE]))
    hass.states.async_set(PERSONNE, "not_home")
    await hass.async_block_till_done(wait_background_tasks=True)
    assert monde.fermer == []
    await passer(hass, freezer, c, secondes=1900)
    assert cibles(monde.fermer) == [SUD]


def test_zones_d_apres_le_nom_puis_le_choix():
    pieces = {"a": {"nom": "Salon", "fenetres": [{"volet": "cover.a", "piloter": True}]},
              "b": {"nom": "Chambre 2", "fenetres": [{"volet": "cover.b", "piloter": True}, {"volet": "cover.c", "piloter": False}]}}
    assert maison.zones({}, pieces) == {"vie": ["cover.a"], "chambres": ["cover.b"], "absent": ["cover.a", "cover.b"]}
    # Choix enregistré ; « cover.b » a été ajouté depuis : il garde les réglages de départ.
    choix = {"volets_connus": ["cover.a"], "zone_vie": [], "zone_chambres": [], "zone_absent": []}
    assert maison.zones(choix, pieces) == {"vie": [], "chambres": ["cover.b"], "absent": ["cover.b"]}


async def test_volet_hors_zone_ni_matin_ni_soir(hass, monde, freezer):
    freezer.move_to(MATIN)
    monde.degres = 8.0
    monde.volet(SUD, "closed")
    c = await monter(hass, creer_entree(reglages=dict(REGLAGES, matin=True, soir=True), volets_connus=[SUD], zone_absent=[SUD]))
    assert monde.ouvrir == []
    monde.volet(SUD, "open")
    await hass.async_block_till_done(wait_background_tasks=True)
    await passer(hass, freezer, c, SOIR)
    assert monde.fermer == []


async def test_ecran_des_choix(hass, monde):
    entree = creer_entree([piece("Chambre", fenetres=[fenetre()])], personnes=[PERSONNE])
    await monter(hass, entree)

    async def ouvrir_ecran():
        r = await hass.config_entries.options.async_init(entree.entry_id)
        return await hass.config_entries.options.async_configure(r["flow_id"], {"next_step_id": "volets"})
    r = await ouvrir_ecran()
    assert r["type"] is FlowResultType.FORM
    propose = {str(k): (k.description or {}).get("suggested_value") for k in r["data_schema"].schema}
    assert propose == {"zone_vie": [], "zone_chambres": [SUD], "zone_absent": [SUD], "personnes": [PERSONNE]}
    r = await hass.config_entries.options.async_configure(r["flow_id"], {"zone_vie": [SUD], "zone_chambres": [SUD]})
    assert r["errors"] == {"base": "zones_doubles"}
    # Tout vider : la valeur d'avant ne revient pas.
    r = await hass.config_entries.options.async_configure(r["flow_id"], {})
    assert r["type"] is FlowResultType.CREATE_ENTRY
    assert [entree.options[c] for c in ("zone_vie", "zone_chambres", "zone_absent", "personnes")] == [[], [], [], []]
    assert entree.options["volets_connus"] == [SUD]


async def test_reste_de_l_essai_nettoye(hass, monde):
    entree = creer_entree()
    entree.add_to_hass(hass)
    hass.config_entries.async_update_entry(entree, minor_version=4)
    registre = er.async_get(hass)
    registre.async_get_or_create("time", DOMAIN, entree.entry_id + "_discret_debut", config_entry=entree)
    assert await hass.config_entries.async_setup(entree.entry_id)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert entree.minor_version == 5 and registre.async_get_entity_id("time", DOMAIN, entree.entry_id + "_discret_debut") is None


async def test_zones_sur_la_page(hass, monde):
    entree = creer_entree([piece("Chambre", fenetres=[fenetre()])])
    await monter(hass, entree)
    page = str(tableau.configuration(hass, entree))
    for texte in ("**Zone vie** : aucun volet", "**Zone chambres** : Volet sud",
                  "**Zone absent (non ouverts en mon absence)** : Volet sud", "Zone chambres, pas avant"):
        assert texte in page, texte


async def bouger(hass, monde, etat):
    monde.volet(SUD, etat)
    await hass.async_block_till_done(wait_background_tasks=True)


async def test_soir_avant_le_coucher(hass, monde, freezer):
    """Coucher vers 17 h 40 : une heure avant, la fermeture est à 16 h 40."""
    freezer.move_to(MATIN)
    c = await monter(hass, creer_entree(reglages=dict(REGLAGES, soir=True, soir_apres=60, soir_avant=True)))
    assert hass.states.get(ETAT).attributes["fermeture_soir"].startswith("16 h")
    await passer(hass, freezer, c, dt.datetime(2043, 1, 15, 15, 20, tzinfo=UTC))
    assert monde.fermer == []
    await passer(hass, freezer, c, dt.datetime(2043, 1, 15, 16, 0, tzinfo=UTC))
    assert cibles(monde.fermer) == [SUD]


@pytest.mark.parametrize("cas", ["personne", "main", "ordre", "personne_suivie", "absence"])
async def test_soir_si_personne_n_est_passe(hass, monde, freezer, cas):
    freezer.move_to(MATIN)
    suivie = cas == "personne_suivie"
    hass.states.async_set(PERSONNE, "home" if suivie else "not_home")
    c = await monter(hass, creer_entree(reglages=dict(REGLAGES, soir=True, soir_vide=True), personnes=[PERSONNE] if suivie else [],
                                        volets_connus=[SUD], zone_vie=[SUD], zone_absent=[]))
    freezer.tick(60)
    if cas in ("main", "ordre", "absence"):
        if cas == "ordre":                           # un ordre de Home Assistant n'est jamais un passage
            await hass.services.async_call("cover", "close_cover", {"entity_id": SUD}, blocking=True)
            monde.fermer.clear()
        await bouger(hass, monde, "closed")
        freezer.tick(400 if cas != "ordre" else 60)
        if cas == "ordre":
            await hass.services.async_call("cover", "open_cover", {"entity_id": SUD}, blocking=True)
        await bouger(hass, monde, "open")
    if cas == "absence":
        c.regler("absent", True)
    await passer(hass, freezer, c, SOIR)
    assert cibles(monde.fermer) == ([] if cas in ("main", "personne_suivie") else [SUD])
    assert ("Pas de fermeture ce soir" in str(c.memoire["journal"])) == (cas in ("main", "personne_suivie"))


async def test_date_de_retour(hass, monde, freezer):
    freezer.move_to(MATIN)
    c = await monter(hass, creer_entree(reglages=REGLAGES))
    date, retour = "switch.a_la_fraiche_arreter_l_absence_a_une_date", "datetime.a_la_fraiche_retour_d_absence"
    for interrupteur in (ABSENT, date):
        await hass.services.async_call("switch", "turn_on", {"entity_id": interrupteur}, blocking=True)
    assert c.retour == dt.datetime(2043, 1, 16, 17, 0, tzinfo=UTC)               # proposé : demain à 18 h
    with pytest.raises(ServiceValidationError):
        await hass.services.async_call("datetime", "set_value", {"entity_id": retour, "datetime": "2043-01-15 08:00:00"}, blocking=True)
    await hass.services.async_call("datetime", "set_value", {"entity_id": retour, "datetime": "2043-01-15 14:00:00"}, blocking=True)
    await passer(hass, freezer, c, dt.datetime(2043, 1, 15, 12, 50, tzinfo=UTC))
    assert c.absent and hass.states.get(ABSENT).state == "on"
    await passer(hass, freezer, c, dt.datetime(2043, 1, 15, 13, 1, tzinfo=UTC))
    assert not c.absent and hass.states.get(ABSENT).state == "off" and hass.states.get(date).state == "off"
    assert any("date de retour" in x for x in c.memoire["journal"])


@pytest.mark.parametrize("degres,choisie,retenue", [(31.0, "equilibre", "fraicheur"), (31.0, "lumiere", "equilibre"),
                                                    (31.0, "fraicheur", "fraicheur"), (22.0, "equilibre", "equilibre")])
async def test_forte_chaleur_renforce_la_protection(hass, monde, freezer, degres, choisie, retenue):
    monde.degres = degres
    c = await monter(hass, creer_entree(reglages={"priorite": choisie}))
    assert c._entrees(dt.datetime.now(UTC))["priorite"] == retenue and c.reglage("priorite") == choisie
    assert hass.states.get(ETAT).attributes["forte_chaleur"] is (choisie != retenue)
    # Elle tient jusqu'au soir, même si les prévisions restantes sont plus douces.
    c.memoire["previsions"]["points"] = [[p[0], 20.0, *p[2:]] for p in c.memoire["previsions"]["points"]]
    c.memoire["previsions"]["loin"] = []
    assert c._entrees(dt.datetime.now(UTC))["priorite"] == retenue
