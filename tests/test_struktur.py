import json
import re
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]
PFADE = re.compile(r"[A-Za-z]:\\|/Users/|/home/|~/\.claude")


def alle_textdateien():
    dateien = []
    for muster in ("*.md", "*.json", "*.py"):
        for p in WURZEL.rglob(muster):
            if {".git", ".venv", "__pycache__"} & set(p.parts):
                continue
            dateien.append(p)
    return sorted(set(dateien))


def test_manifest():
    d = json.loads((WURZEL / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert d["name"] == "seo-pruefablauf"
    assert d["license"] == "MIT"
    assert d["version"]


def test_versionen_gleich():
    plugin = json.loads((WURZEL / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    markt = json.loads((WURZEL / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    assert plugin["version"] == markt["plugins"][0]["version"]


def test_marketplace():
    d = json.loads((WURZEL / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    assert len(d["plugins"]) == 1
    assert d["plugins"][0]["name"] == "seo-pruefablauf"


def test_keine_gedankenstriche():
    for p in alle_textdateien():
        t = p.read_text(encoding="utf-8")
        assert chr(0x2014) not in t and chr(0x2013) not in t, str(p)


def test_keine_absoluten_pfade():
    for p in alle_textdateien():
        if p.name == "test_struktur.py" and p.parent.name == "tests":
            continue
        m = PFADE.search(p.read_text(encoding="utf-8"))
        assert m is None, f"{p}: {m.group(0) if m else ''}"


LEITFADEN = WURZEL / "skills" / "seo-pruefablauf" / "leitfaden.md"
LEITFADEN_UEBERSCHRIFTEN = [
    "## Wie dieser Leitfaden gemeint ist",
    "## Auffrischen",
    "## Letzte Ranking-Updates",
    "## Umgang mit einem Core Update",
    "## Umgang mit einem Spam-Update",
    "## Manuelle Maßnahmen",
    "## Vor dem Schreiben: Suchintention und Zuständigkeit",
    "## Schreiben (Faustregeln)",
    "## Selbstprüfung für jede Seite",
    "## KI-Texte und KI-Bilder",
    "## AI Overviews und AI Mode",
    "## Seitenerlebnis und Technik",
    "## Strukturierte Daten",
    "## Themen mit hoher Tragweite (YMYL)",
    "## Nur für Shops",
    "## Recht",
    "## Spam-Richtlinien (Kurzliste)",
    "## Quellen",
]


def _leitfaden_text():
    return LEITFADEN.read_text(encoding="utf-8")


def _abschnitt(text, ueberschrift):
    zeilen = text.splitlines()
    i = zeilen.index(ueberschrift)
    ende = len(zeilen)
    for j in range(i + 1, len(zeilen)):
        if zeilen[j].startswith("## "):
            ende = j
            break
    return "\n".join(zeilen[i + 1:ende])


def test_leitfaden_ueberschriften():
    zeilen = _leitfaden_text().splitlines()
    pos = -1
    for u in LEITFADEN_UEBERSCHRIFTEN:
        assert u in zeilen, u
        neu = zeilen.index(u)
        assert neu > pos, f"Reihenfolge: {u}"
        pos = neu


def test_leitfaden_quellen():
    quellen = _abschnitt(_leitfaden_text(), "## Quellen")
    eintraege = [z for z in quellen.splitlines() if z.startswith("- ")]
    assert eintraege
    for z in eintraege:
        assert "https://" in z, z
        assert re.search(r"\((Stand|gelesen) \d{2}\.\d{2}\.\d{4}", z), z


def test_leitfaden_stand():
    kopf = "\n".join(_leitfaden_text().splitlines()[:10])
    assert re.compile(r"^Stand: \d{2}\.\d{2}\.\d{4}", re.M).search(kopf)


def test_leitfaden_auffrischen():
    a = _abschnitt(_leitfaden_text(), "## Auffrischen")
    assert "https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history" in a
    assert "https://developers.google.com/search/updates" in a
    assert "nur der Herausgeber" in a


SKILL = WURZEL / "skills" / "seo-pruefablauf"
VORLAGEN = SKILL / "vorlagen"
EINSTELLUNGS_SCHLUESSEL = [
    "Website", "Sprache", "Zweck", "Bauart", "Shop", "Freigabe durch",
    "Korrekturleser", "Ohne Freigabe erlaubt", "Veröffentlichen",
    "Search Console", "Weitere Werkzeuge", "Verbotene Vermerke",
    "Eingerichtet am",
]
PROTOKOLLKOPF = (
    "| Datum | URL | Änderung | Freigabe | Status | Klicks | Impressionen "
    "| Position | Top-Suchbegriffe | Nachkontrolle ab | Ergebnis |"
)


def test_vorlagen_vorhanden():
    for n in ("einstellungen.md", "hausregeln.md", "fakten.md", "protokoll.md"):
        assert (VORLAGEN / n).is_file(), n
    assert (SKILL / "einrichtung.md").is_file()


def test_protokollkopf():
    zeilen = (VORLAGEN / "protokoll.md").read_text(encoding="utf-8").splitlines()
    assert PROTOKOLLKOPF in zeilen
    trenn = zeilen[zeilen.index(PROTOKOLLKOPF) + 1]
    assert re.fullmatch(r"\|(\s*-+\s*\|){11}", trenn), trenn


def test_einstellungen_schluessel():
    text = (VORLAGEN / "einstellungen.md").read_text(encoding="utf-8")
    zeilen = re.sub(r"<!--.*?-->", "", text, flags=re.S).splitlines()
    for s in EINSTELLUNGS_SCHLUESSEL:
        n = sum(1 for z in zeilen if z.startswith(f"- {s}:"))
        assert n == 1, f"{s}: {n}x"


def test_einrichtung_kernpunkte():
    t = (SKILL / "einrichtung.md").read_text(encoding="utf-8").lower()
    for k in ("search console", "meta-tag", "ersetzt keine rechtsberatung",
              "offen:", "kein durchgang", "## recht", "## nur für shops"):
        assert k in t, k
    assert re.search(r"veröffentlichen.{0,200}vorgabe.{0,40}nutzer", t, re.S) or \
        re.search(r"vorgabe.{0,40}`nutzer`", t, re.S)


def test_vorlagen_formate():
    fakten = (VORLAGEN / "fakten.md").read_text(encoding="utf-8")
    muster = re.compile(r"^- .+ \(Quelle: .+, Stand \d{2}\.\d{2}\.\d{4}\)$")
    kommentare = re.findall(r"<!--(.*?)-->", fakten, re.S)
    assert any(muster.match(z.strip()) for k in kommentare for z in k.splitlines())
    echte = re.sub(r"<!--.*?-->", "", fakten, flags=re.S)
    assert not any(muster.match(z) for z in echte.splitlines())
    regeln = (VORLAGEN / "hausregeln.md").read_text(encoding="utf-8")
    assert "## Recht" in regeln.splitlines()
    assert re.search(
        r"<!--.*?- <Regel> \(Quelle: <URL>, geprüft <TT\.MM\.JJJJ>, bestätigt durch Nutzer\).*?-->",
        regeln, re.S)
    assert "- offen: <Frage> (gesucht in: <Quellen>)" in regeln


def test_skill_frontmatter():
    import yaml
    t = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---", t, re.DOTALL)
    assert m
    d = yaml.safe_load(m.group(1))
    assert d["name"] == "seo-pruefablauf"
    roh = [z for z in m.group(1).splitlines() if z.startswith("description:")]
    assert roh and roh[0].split(":", 1)[1].strip().startswith('"')


def test_pruefer_platzhalter():
    t = (SKILL / "pruefer-auftrag.md").read_text(encoding="utf-8")
    for n in ("LEITFADEN_PFAD", "DATEN_PFAD", "SEITE_URL", "ENTWURF_PFAD",
              "BRIEFING", "NACHPRUEFUNG"):
        assert re.search(r"^.*\{" + n + r"\}\s*$", t, re.M), n


def test_skill_kernpunkte():
    t = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    auff = _abschnitt(_leitfaden_text(), "## Auffrischen")
    urls = re.findall(r"https://\S+", auff)
    assert len(urls) == 2
    for k in ("einrichtung.md", "Search Console", "wartet auf Veröffentlichung",
              "zwölf Monate", 'model: "opus"', "28 Tage", "Zweig `seo/<seite>`",
              "date +%d.%m.%Y", *urls):
        assert k in t, k


def test_pruefer_kernpunkte():
    t = (SKILL / "pruefer-auftrag.md").read_text(encoding="utf-8")
    for k in ("## Muss", "## Abwägen", "Eine fehlende Aussage ist kein Mangel",
              "an geänderter Stelle, kein neues Thema", "- keine"):
        assert k in t, k


def test_readme_installation():
    t = (WURZEL / "README.md").read_text(encoding="utf-8")
    assert "/plugin marketplace add gunnarmech/seo-pruefablauf" in t
    assert "/plugin install seo-pruefablauf@seo-pruefablauf" in t


def test_skill_heutiges_datum_und_fristen():
    t = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    vor = t.split("## Vor Schritt 1", 1)[1].split("## Harte Grenzen", 1)[0]
    erste = [z for z in vor.splitlines() if z.startswith("- ")][0]
    for k in ("heutige Datum", "date +%d.%m.%Y", "zwölf Monate", "drei Monate", "vier Wochen"):
        assert k in erste, k


def test_skill_zweige_und_protokoll():
    t = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    for k in ("seo/<seite>", "seo/einrichtung", "git branch -a --no-merged",
              "git show <zweig>:seo/protokoll.md", "(Zweig seo/startseite)"):
        assert k in t, k
    e = (SKILL / "einrichtung.md").read_text(encoding="utf-8")
    assert "seo/einrichtung" in e


def test_skill_korrekturleser_uebergang():
    t = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    for k in ("Eingebaut wird erst nach dem Okay des Korrekturlesers",
              "Zeilen mit Status `wartet auf Korrektur`",
              "ausschließlich streichen oder umformulieren",
              "Vorschlag für einen neuen Durchgang"):
        assert k in t, k


def test_skill_cms_veroeffentlichen():
    t = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    cms = t.split("- **CMS: <Name>:**", 1)[1].split("\n\n", 1)[0]
    for k in ("unveröffentlichten Entwurf", "vor jedem Schreibzugriff, der live wirkt",
              "wartet auf Veröffentlichung"):
        assert k in cms, k


def test_exakter_seitenfilter():
    for n in ("SKILL.md", "einrichtung.md"):
        t = (SKILL / n).read_text(encoding="utf-8")
        assert "exakt" in t and "vollständige Seiten-URL" in t, n
        assert "URL enthält" in t, n
    t = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert "identischem Filter" in t


def test_skill_rich_results_und_schlussbericht():
    t = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert "Bei `Veröffentlichen: Nutzer` jetzt den Rich-Results-Test" in t
    schluss = t.split("## Schlussbericht", 1)[1]
    assert "`offen:`" in schluss


def test_einrichtung_hausregeln_abfragen():
    t = (SKILL / "einrichtung.md").read_text(encoding="utf-8")
    assert "Hausregeln: Schreibweisen, Marke, Stil, verbotene Begriffe" in t
    assert "keine besonderen" in t


def test_readme_start_und_aktivierung():
    t = (WURZEL / "README.md").read_text(encoding="utf-8")
    assert "/seo-pruefablauf:seo-pruefablauf" in t
    assert '"extraKnownMarketplaces"' in t and '"enabledPlugins"' in t
    assert "Cloud-Sitzungen" in t
