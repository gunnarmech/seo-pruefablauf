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
