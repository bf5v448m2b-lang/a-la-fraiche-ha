"""Banc des langues : catalogues complets, phrases composées retrouvées, français inchangé. Sans Home Assistant."""
import json
import os
import re
import sys

RACINE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(RACINE, "outils"))
import langues as outil  # noqa: E402

pur = outil.pur


def test_catalogues_complets():
    assert outil.controler() == []


def test_noms_de_l_integration():
    for langue in pur.LANGUES:
        ecran = json.loads((outil.COMPOSANT / "translations" / (langue + ".json")).read_text(encoding="utf-8"))
        assert ecran["title"] == outil.NOMS[langue] == pur.charger(langue)(outil.NOMS["fr"])


def test_francais_inchange():
    fr = pur.charger("fr")
    for texte in ("Cette nuit : ouvrez à 22 h 15.", "| Dehors | {{ x }} |", None, 3):
        assert fr(texte) is texte
    donnees = {"a": ["24,5 °C"]}
    assert fr.tout(donnees) is donnees and fr.page(donnees) is donnees


def test_choix_de_la_langue():
    assert [pur.choisir(x) for x in ("fr", "fr-CA", "de-CH", "en-GB", "sv", None, "pt-BR")] == ["fr", "fr", "de", "en", "en", "fr", "en"]


def test_phrases_composees():
    t = pur.Traducteur("en", {
        "{0} : aérez jusqu'à {1}, puis refermez.": "{0}: air out until {1}, then close.", "Cette nuit": "Tonight",
        "Pluie annoncée vers {0} : ouvrez les fenêtres abritées.": "Rain expected around {0}: open sheltered windows.",
        "« {0} » peut perdre environ {1} °C.": "“{0}” can lose about {1} °C.", "Volets": "Shutters", "De {0} à {1}": "From {0} to {1}",
        "(météo)": "(forecast)", "Dehors{0}": "Outside{0}", "jeudi": "on Thursday", "il fera {0} {1}": "{0} {1}"})
    assert t("Cette nuit : aérez jusqu'à 7 h 30, puis refermez. Pluie annoncée vers 21 h : ouvrez les fenêtres abritées.") == \
        "Tonight: air out until 7:30, then close. Rain expected around 21:00: open sheltered windows."
    assert t("« Volets » peut perdre environ 2,5 °C.") == "“Volets” can lose about 2.5 °C."          # le nom d'une pièce ne change pas
    assert t("## De {{ de }} à {{ a_ }}\n{%- if x %}\n- Volets{% endif %}") == "## From {{ de }} to {{ a_ }}\n{%- if x %}\n- Shutters{% endif %}"
    assert t("| Dehors{{ ' (météo)' if y else '' }} | {{ z | string | replace('.', ',') }} |") == \
        "| Outside{{ ' (forecast)' if y else '' }} | {{ z | string }} |"
    quand = "%02d/%02d 21:05 · " % (27, 12)            # date du journal
    assert t(quand + "Cette nuit") == quand + "Tonight" and t("il fera 24,5 °C jeudi") == "24.5 °C on Thursday"
    assert t.page({"type": "Volets", "title": "Volets", "cards": [{"content": "Volets"}]}) == {
        "type": "Volets", "title": "Shutters", "cards": [{"content": "Shutters"}]}
    assert t.tout({"Volets": ["Volets", 3, None]}) == {"Volets": ["Shutters", 3, None]}


def test_durees():
    """« 3 h 20 » est une heure ou une durée, selon la phrase."""
    t = pur.Traducteur("en", {"Déjà {0} de marche aujourd'hui.": "Already {0} of running time today.", "Départ à {0}.": "Start at {0}."})
    assert t("Déjà 3 h 20 de marche aujourd'hui.") == "Already 3 h 20 min of running time today." and t("Départ à 3 h 20.") == "Start at 3:20."


def test_guillemets_des_noms():
    """Une liste de noms composée par le code prend les guillemets de la langue."""
    t = pur.Traducteur("de", {"Sans tenir compte de {0} : cette pièce.": "Ohne {0}: dieser Raum."})
    assert t("Sans tenir compte de « Salon », « Bureau 2 » : cette pièce.") == "Ohne „Salon“, „Bureau 2“: dieser Raum."


def test_article_devant_une_heure():
    it, es = pur.Traducteur("it", {"de {0} à {1}": "dalle {0} alle {1}"}), pur.Traducteur("es", {"ouvrez à {0}": "abre a las {0}"})
    assert it("de 21 h 15 à 1 h 15") == "dalle 21:15 all'1:15" and it("de 1 h à 11 h") == "dall'1:00 alle 11:00"
    assert es("ouvrez à 1 h 30") == "abre a la 1:30" and es("ouvrez à 11 h") == "abre a las 11:00"


def test_jinja_garde():
    """Une traduction ne perd ni balise, ni entité, et n'ajoute pas d'apostrophe dans une valeur Jinja."""
    for langue in pur.LANGUES:
        for source, cible in json.loads((outil.COMPOSANT / "textes" / (langue + ".json")).read_text(encoding="utf-8")).items():
            assert "{{" not in cible and "{%" not in cible and not re.search(r"\s$|^\s", cible), (langue, source)


def test_dessins():
    for source in outil.dessins():
        for langue in pur.LANGUES:
            assert (source.parent / langue / source.name).exists(), (langue, source.name)
