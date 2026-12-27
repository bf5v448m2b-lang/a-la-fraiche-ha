"""Page « À la fraîche » du bandeau latéral : l'aération, puis les réglages. Reconstruite à chaque ouverture. Facultative."""
import json
import logging

from homeassistant.helpers import entity_registry as er

from .const import CLE_PANNEAU, DOMAIN, TITRE

_LOGGER = logging.getLogger(__name__)

URL = "a-la-fraiche"
ICONE = "mdi:sun-thermometer-outline"
LIEN_REGLAGES = "/config/integrations/integration/" + DOMAIN

# Les gabarits reçoivent les identifiants actuels des entités (elles ont pu être renommées).
TEXTE_ETAT = """{%% if is_state('%(etat)s', 'reel') %%}**Pilotage réel** : les volets sont commandés.
{%%- else %%}**Simulation** : aucun volet ne bouge.{%% endif %%}
{%%- set d = state_attr('%(etat)s', 'derniere_decision') %%}{%% if d %%}

{{ d }}{%% endif %%}"""
TEXTE_AERER = """{%% set a = states['%(moment)s'].attributes if states['%(moment)s'] else {} %%}
{%%- if has_value('%(debut)s') and has_value('%(fin)s') -%%}
{%% set de = as_timestamp(states('%(debut)s')) | timestamp_custom('%%-H h %%M') %%}{%% set a_ = as_timestamp(states('%(fin)s')) | timestamp_custom('%%-H h %%M') -%%}
## De {{ de }} à {{ a_ }}
{%%- if is_state('%(moment)s', 'on') %%}

**C'est le moment** : gardez les fenêtres ouvertes jusqu'à {{ a_ }}.{%% endif %%}
{%%- if a.get('gain') and a.get('piece') %%}

« {{ a['piece'] }} » peut perdre environ {{ a['gain'] | string | replace('.', ',') }} °C.{%% endif %%}
{%%- if a.get('anticipation') %%}

{{ a['anticipation'] }}{%% endif %%}
{%%- if a.get('intemperie') %%}

{{ a['intemperie'] }}{%% endif %%}
{%%- else -%%}
## Rien de prévu

{{ a.get('explication') or 'En attente du premier calcul.' }}{%% endif %%}"""
TEXTE_ANTICIPER = ("Regarde les prévisions sur 7 jours au lieu de 48 heures. Quand la chaleur approche, vous aérez dès les nuits d'avant : "
                   "la maison l'aborde plus fraîche.")
# Le détail de chaque pièce est « de … à …, gain » ou « inutile, raison » : seul le début tient sur un téléphone.
LIGNE_AERER = ("| %(nom)s | {{ (state_attr('%(maximum)s', 'actuelle') or '?') | string | replace('.', ',') }}"
               " | {{ ((state_attr('%(moment)s', 'par_piece') or {}).get(%(cle)s) or '?').split(',')[0] }} |")
# Thermomètre muet ou au soleil : la valeur de la météo le remplace, et la ligne le dit.
LIGNE_DEHORS = ("| Dehors{{ ' (météo)' if state_attr('%(moment)s', 'dehors_meteo') else '' }}"
                " | {{ (state_attr('%(moment)s', 'dehors') or 0) | string | replace('.', ',') if state_attr('%(moment)s', 'dehors') is not none else '?' }} | |")
LIGNE_PIECE = ("| %(nom)s | {%% if has_value('%(maximum)s') %%}{{ (state_attr('%(maximum)s', 'actuelle') or '?') | string | replace('.', ',') }}"
               " | {{ states('%(maximum)s') | float | round(1) | string | replace('.', ',') }}"
               " | {{ state_attr('%(maximum)s', 'volets') }}{%% else %%}? | ? | ?{%% endif %%} |")


# (titre du groupe, [(réglage, nom, interrupteur dont il dépend ou None)]) : sans son interrupteur, un réglage disparaît.
MESSAGES = (
    ("Prévision du soir", (("message_creneau", "Recevoir la prévision", None), ("heure_annonce", "Envoyée à", "message_creneau"))),
    ("Au bon moment", (("alerte_ouvrir", "Pour ouvrir", None), ("alerte_fermer", "Pour refermer", None))),
    ("Notifications standards", (("calme", "Les désactiver", None), ("calme_debut", "De", "calme"), ("calme_fin", "À", "calme"))),
    ("Notifications urgentes", (
        ("sourdine", "Les désactiver", None), ("sourdine_debut", "De", "sourdine"), ("sourdine_fin", "À", "sourdine"),
        ("discret", "Les remplacer par des standards", None), ("discret_debut", "De", "discret"), ("discret_fin", "À", "discret"))))


def configuration(hass, entree):
    registre = er.async_get(hass)
    ids = {e.unique_id: e.entity_id for e in er.async_entries_for_config_entry(registre, entree.entry_id) if not e.disabled_by}

    def maison(cle):
        return ids.get("%s_%s" % (entree.entry_id, cle))

    def tuile(cle, *fonctions, **details):
        return [dict({"type": "tile", "entity": maison(cle)}, **dict(details, features=[{"type": f} for f in fonctions]))] \
            if maison(cle) else []

    def titre(texte, icone):
        return {"type": "heading", "heading": texte, "icon": icone}

    def texte(contenu):
        return {"type": "markdown", "text_only": True, "content": contenu}
    pieces = [{"nom": p["nom"].replace("|", "/").capitalize() if p["nom"].islower() else p["nom"].replace("|", "/"),
               "cle": json.dumps(p["nom"], ensure_ascii=False), "maximum": ids["%s_maximum_prevu" % i], "moment": maison("moment_aerer")}
              for i, p in entree.runtime_data.pieces.items() if "%s_maximum_prevu" % i in ids]
    aucune = "Aucune pièce. [Ajoutez-en une](%s)." % LIEN_REGLAGES
    # Première page : l'aération, rien d'autre.
    aerer = []
    if maison("aerer_debut") and maison("aerer_fin") and maison("moment_aerer"):
        aerer.append([titre("Prochaine aération", "mdi:window-open-variant"), texte(TEXTE_AERER % {
            "debut": maison("aerer_debut"), "fin": maison("aerer_fin"), "moment": maison("moment_aerer")})])
        aerer.append([titre("Pièce par pièce", "mdi:floor-plan"), texte(
            "\n".join(["| Pièce | °C | Aérer |", "|:--|--:|:--|", LIGNE_DEHORS % {"moment": maison("moment_aerer")}] + [LIGNE_AERER % p for p in pieces])
            if pieces else aucune)])
    # Seconde page : les volets et les réglages.
    volets = [titre("Volets", "mdi:window-shutter")]
    if maison("etat"):
        volets.append(texte(TEXTE_ETAT % {"etat": maison("etat")}))
    volets += tuile("pilotage_reel", "toggle") + tuile("limite", "numeric-input", name="Température maximale") \
        + tuile("priorite", "select-options")
    volets.append(texte("\n".join(["| Pièce | °C | Max prévu | Volets |", "|:--|--:|--:|:--|"] + [LIGNE_PIECE % p for p in pieces])
                        if pieces else aucune))
    aeration = tuile("anticiper", "toggle", name="Anticiper les fortes chaleurs")
    if aeration:
        aeration = [titre("Aération", "mdi:window-open-variant")] + aeration + [texte(TEXTE_ANTICIPER)]
    messages = []
    def si(ligne, **etats):
        return {"type": "conditional", "conditions": [{"entity": maison(c), "state": e} for c, e in etats.items()], "row": ligne}
    for groupe, reglages in MESSAGES:
        lignes = [si(ligne, **{depend: "on"}) if depend and maison(depend) else ligne for ligne, depend in [
            ({"entity": maison(cle), "name": nom}, depend) for cle, nom, depend in reglages if maison(cle)]]
        messages += [{"type": "section", "label": groupe}] + lignes if lignes else []
    if maison("discret") and maison("jour"):         # seconde plage : un bouton l'ajoute, un autre la retire
        def bouton(nom, signe, action):
            return {"type": "button", "name": nom, "icon": "mdi:clock-plus-outline" if signe == "+" else "mdi:clock-minus-outline",
                    "action_name": signe, "tap_action": {"action": "perform-action", "perform_action": "switch." + action,
                                                         "target": {"entity_id": maison("jour")}}}
        messages.append(si(bouton("Ajouter une plage", "+", "turn_on"), discret="on", jour="off"))
        messages += [si({"entity": maison(cle), "name": nom}, discret="on", jour="on")
                     for cle, nom in (("jour_debut", "Puis de"), ("jour_fin", "À")) if maison(cle)]
        messages.append(si(bouton("Retirer cette plage", "−", "turn_off"), discret="on", jour="on"))
    notifications = [titre("Notifications", "mdi:bell-outline")]
    if messages:                                     # carte « entities » : tout s'y règle directement
        notifications.append({"type": "entities", "entities": messages})
    notifications.append(texte("[Pièces, fenêtres et autres réglages](%s)" % LIEN_REGLAGES))
    return {"title": TITRE, "views": [
        {"title": nom, "path": chemin, "icon": icone, "type": "sections", "max_columns": 2,
         "sections": [{"type": "grid", "cards": cartes} for cartes in blocs]}
        for nom, chemin, icone, blocs in (("Aération", "aeration", "mdi:weather-windy", aerer),
                                          ("Réglages", "reglages", "mdi:tune", [volets, aeration + notifications])) if blocs]}


def _tableaux(hass):
    from homeassistant.components.lovelace.const import LOVELACE_DATA
    return hass.data[LOVELACE_DATA].dashboards


def _creer(hass, fabrique):
    from homeassistant.components.lovelace.dashboard import LovelaceConfig
    from homeassistant.helpers.json import json_bytes, json_fragment

    class Page(LovelaceConfig):
        def __init__(self):
            super().__init__(hass, URL, {"mode": "yaml", "title": TITRE, "icon": ICONE, "show_in_sidebar": True,
                                         "require_admin": False})
            self.fabrique = fabrique

        @property
        def mode(self):
            return "yaml"

        async def async_get_info(self):
            return {"mode": "yaml", "views": 2}

        async def async_load(self, force):
            return self.fabrique()

        async def async_json(self, force):
            return json_fragment(json_bytes(self.fabrique()))
    return Page()


def inscrire(hass, entree):
    """Ajoute la page, ou la retire si l'option est décochée. Un échec n'empêche jamais l'intégration de marcher."""
    if not entree.options.get(CLE_PANNEAU, True):
        return retirer(hass)
    try:
        from homeassistant.components import frontend
        tableaux = _tableaux(hass)

        def fabrique():
            return configuration(hass, entree)
        if getattr(tableaux.get(URL), "fabrique", None) is not None:
            tableaux[URL].fabrique = fabrique        # rechargement : la page est restée en place
            return
        if URL in tableaux:
            raise ValueError("adresse déjà utilisée par un autre tableau de bord")
        frontend.async_register_built_in_panel(hass, "lovelace", sidebar_title=TITRE, sidebar_icon=ICONE, frontend_url_path=URL,
                                               config={"mode": "yaml"}, require_admin=False)
        tableaux[URL] = _creer(hass, fabrique)
    except Exception as erreur:  # noqa: BLE001
        _LOGGER.warning("Page non ajoutée au bandeau : %s", erreur)


def retirer(hass):
    try:
        from homeassistant.components import frontend
        tableaux = _tableaux(hass)
        if getattr(tableaux.get(URL), "fabrique", None) is not None:
            tableaux.pop(URL)
            frontend.async_remove_panel(hass, URL)
    except Exception as erreur:  # noqa: BLE001
        _LOGGER.debug("Page non retirée : %s", erreur)
