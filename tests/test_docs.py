"""Banc de la documentation : liens, images, schémas lisibles, longueurs, style, chiffres identiques à ceux du cœur.

Se lance seul (`python3 -B tests/test_docs.py`) ou avec pytest. Sans Home Assistant.
"""
import datetime  # noqa: F401  (avant le dossier de l'intégration, qui a son propre datetime.py)
import json
import os
import re
import struct
import sys
import unicodedata
import xml.etree.ElementTree as ET

RACINE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(RACINE, "custom_components", "a_la_fraiche"))
import coeur  # noqa: E402

PAGES = {"README.fr.md": 660, "CHANGELOG.fr.md": 380, "docs/GUIDE.md": 1620, "docs/FONCTIONNEMENT.md": 1610}


LANGUES = ("en", "de", "nl", "it", "es", "pl")
TRADUITES = ["README.md", "CHANGELOG.md", "llms.txt"] + ["docs/%s/%s.md" % (l, p) for l in LANGUES for p in ("README", "GUIDE", "HOW_IT_WORKS")
                                                         if (l, p) != ("en", "README")]


def lire(chemin):
    with open(os.path.join(RACINE, chemin), encoding="utf-8") as f:
        return f.read()


def ancres(texte):
    trouvees = set()
    for titre in re.findall(r"^#+ (.+)$", texte, re.M):
        garde = "".join(x for x in titre.lower() if x.isalnum() or x in " -_" or unicodedata.combining(x))
        trouvees.add(garde.replace(" ", "-"))
    return trouvees


def test_liens_et_images():
    for page in list(PAGES) + TRADUITES:
        texte, dossier = lire(page), os.path.dirname(os.path.join(RACINE, page))
        cibles = re.findall(r"\]\(([^)]+)\)", texte) + re.findall(r'src="([^"]+)"', texte)
        for cible in cibles:
            if cible.startswith("http"):
                continue
            fichier, _, ancre = cible.partition("#")
            chemin = os.path.normpath(os.path.join(dossier, fichier)) if fichier else os.path.join(RACINE, page)
            assert os.path.exists(chemin), (page, cible)
            if ancre:
                assert ancre in ancres(lire(os.path.relpath(chemin, RACINE))), (page, cible)
        for texte_image in re.findall(r"!\[([^\]]*)\]", texte) + re.findall(r'alt="([^"]*)"', texte):
            assert len(texte_image.split()) >= 5, (page, texte_image)


def test_langues_au_complet():
    """Mêmes titres, mêmes tableaux, mêmes images que la page française ; et les boutons cités sont ceux de l'interface."""
    chemin = os.path.join(RACINE, "custom_components", "a_la_fraiche")
    with open(os.path.join(chemin, "translations", "fr.json"), encoding="utf-8") as f:
        fr = json.load(f)
    for langue in LANGUES:
        with open(os.path.join(chemin, "translations", langue + ".json"), encoding="utf-8") as f:
            ecran = json.load(f)
        with open(os.path.join(chemin, "textes", langue + ".json"), encoding="utf-8") as f:
            noms = json.load(f)

        def paires(a, b):
            for c, v in a.items():
                if isinstance(v, dict):
                    paires(v, b[c])
                else:
                    noms.setdefault(v, b[c])
        paires(fr, ecran)
        for source, page in (("README.fr.md", "README.md" if langue == "en" else "docs/%s/README.md" % langue),
                             ("docs/GUIDE.md", "docs/%s/GUIDE.md" % langue), ("docs/FONCTIONNEMENT.md", "docs/%s/HOW_IT_WORKS.md" % langue)):
            a, b = lire(source), lire(page)
            for motif in (r"^#+ ", r"^\|", r"^[-*] ", r"^\d\. ", r"!\["):
                assert len(re.findall(motif, a, re.M)) == len(re.findall(motif, b, re.M)), (page, motif)
            for nom in set(re.findall(r"\*\*([^*]+?)[ .:?]*\*\*", a)):
                if nom in noms:
                    assert noms[nom].lower() in b.lower(), (page, nom, noms[nom])


def test_longueurs():
    for page, maximum in PAGES.items():
        nombre = len(re.findall(r"[\wÀ-ÿ'’]+", lire(page)))
        assert nombre <= maximum, "%s : %d mots sur %d" % (page, nombre, maximum)


def test_style():
    for page in PAGES:
        texte = lire(page)
        assert not re.search("[–—]", texte), "%s : tiret long" % page
        assert not re.search(r"\b(simplement|crucial|afin de|il est important)\b", texte, re.I), page
        assert not re.search(r"\bpas [^.;:|]{1,40}, mais\b", texte), page
        assert not re.search(r"\b(cover|sensor|switch|weather|binary_sensor|input_\w+)\.[a-z_]+", texte), "%s : identifiant" % page


def test_aucune_coordonnee_ni_adresse():
    for page in PAGES:
        texte = lire(page)
        assert not re.search(r"\b\d{1,2}[.,]\d{3,}\b|\b(?:\d{1,3}\.){3}\d{1,3}\b|[\w.+-]+@[\w-]+\.\w+", texte), page


def test_schemas():
    dossier = os.path.join(RACINE, "docs", "images")
    noms = sorted(n for n in os.listdir(dossier) if n.endswith(".svg"))
    assert noms == ["budget-soleil.svg", "heures-notifications.svg", "mesurer-fenetre.svg", "page-aeration.svg", "page-reglages.svg",
                    "parcours.svg", "soiree.svg"]
    pages = "".join(lire(p) for p in PAGES)
    for nom in noms:
        source = lire(os.path.join("docs", "images", nom))
        racine = ET.fromstring(source)
        espace = "{http://www.w3.org/2000/svg}"
        assert nom in pages and "prefers-color-scheme:dark" in source and 'class="fond"' in source, nom
        assert int(racine.get("width")) <= 360 and racine.find(espace + "title").text and racine.find(espace + "desc").text
        tailles = [int(t.get("font-size")) for t in racine.iter(espace + "text")]
        assert min(tailles) >= 12, (nom, min(tailles))


def test_icones():
    for nom, cote in (("icon.png", 256), ("icon@2x.png", 512)):
        with open(os.path.join(RACINE, "custom_components", "a_la_fraiche", "brand", nom), "rb") as f:
            entete = f.read(24)
        assert entete[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", entete[16:24]) == (cote, cote), nom


def test_chiffres_identiques_au_coeur():
    page, guide = lire("docs/FONCTIONNEMENT.md"), lire("docs/GUIDE.md")
    assert "sur %d heures" % coeur.HORIZON_H in page and "sur %d heures" % coeur.HORIZON_H in lire("README.fr.md")
    assert "inférieure à %d °C en moyenne sur 48 heures" % coeur.DEHORS_FROID_C in page
    assert "Fermeture %d minutes avant" % (coeur.AVANCE_FERMETURE_H * 60) in page
    assert "environ %d %% du soleil" % round(coeur.FACTEUR_SOLAIRE_DEFAUT * 100) in page
    assert "environ %d %%." % round(coeur.TRANSMISSION_FERME * 100) in page
    assert "sur 24 heures est inférieure à %d °C" % coeur.DEHORS_MIN_APPRENTISSAGE in page
    assert "au moins %d °C de moins dehors" % coeur.ECART_AERER_C in page
    assert "%d °C au départ" % coeur.LIMITE_DEFAUT in guide
    assert "vise %d °C sous votre limite" % -coeur.REGLES_PRIORITE["fraicheur"][0] in guide


def test_depot():
    hacs = json.loads(lire("hacs.json"))
    assert hacs["name"] == "Cool Spell (À la fraîche)" and hacs["homeassistant"] == "2026.12.0"
    validation = lire(".github/workflows/validation.yml")
    assert "hassfest" in validation and "hacs/action" in validation and "ignore" not in validation
    assert lire("LICENSE").startswith("MIT License")
    manifeste = os.path.join("custom_components", "a_la_fraiche", "manifest.json")
    if os.path.exists(os.path.join(RACINE, manifeste)):
        assert "## %s" % json.loads(lire(manifeste))["version"] in lire("CHANGELOG.md") and "## %s" % json.loads(lire(manifeste))["version"] in lire("CHANGELOG.fr.md")


def test_noms_des_reglages():
    """Les réglages cités dans le guide portent le même nom dans l'interface."""
    chemin = os.path.join("custom_components", "a_la_fraiche", "translations", "fr.json")
    if not os.path.exists(os.path.join(RACINE, chemin)):
        return
    interface, guide = lire(chemin) + lire("custom_components/a_la_fraiche/tableau.py"), lire("docs/GUIDE.md")    # la page a ses propres noms
    for nom in ("Pilotage réel", "Protection solaire", "Isolation de nuit", "Conseils d'aération", "Heure de la prévision", "Notification pour ouvrir", "Activées", "Limitées", "Les remplacer par des standards", "Priorité", "Lumière",
                "Équilibre", "Fraîcheur", "Température maximale", "Ouverture au plus tôt", "Ajouter une pièce", "Dans le toit",
                "Soleil caché en dessous de", "Soleil caché au-dessus de"):
        assert nom in interface.replace("’", "'") and nom in guide, nom


if __name__ == "__main__":
    echecs = 0
    for nom, essai in sorted((n, f) for n, f in globals().items() if n.startswith("test_") and callable(f)):
        try:
            essai()
            print("  OK    " + nom)
        except Exception as err:  # noqa: BLE001
            echecs += 1
            print("  ÉCHEC %s : %s %s" % (nom, type(err).__name__, err))
    print("RESULTAT:", "ÉCHEC (%d)" % echecs if echecs else "OK")
    sys.exit(1 if echecs else 0)
