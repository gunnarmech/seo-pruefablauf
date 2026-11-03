import json
import re
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]
PFADE = re.compile(r"[A-Za-z]:\\|/Users/|/home/|~/\.claude")


def alle_textdateien():
    dateien = []
    for muster in ("*.md", "*.json", "*.py"):
        for p in WURZEL.rglob(muster):
            if ".git" in p.parts:
                continue
            dateien.append(p)
    return sorted(set(dateien))


def test_manifest():
    d = json.loads((WURZEL / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert d["name"] == "seo-pruefablauf"
    assert d["license"] == "MIT"
    assert d["version"]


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
