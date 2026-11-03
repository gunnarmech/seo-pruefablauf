# Einrichtung beim ersten Aufruf

Diese Anweisung gilt für dich, Claude, als Ausführenden des Skills. Sie greift,
wenn im Projekt `seo/einstellungen.md` fehlt. Solange die Einrichtung nicht
abgeschlossen ist, gibt es keinen Prüfdurchgang.

## 1. Alle Fragen auf einmal

Stelle dem Nutzer in einer einzigen Nachricht alle Fragen, jede mit einer
Vorgabe, die du aus dem Projekt ableitest oder die unten steht. Ein Wort
zur Bestätigung soll reichen. Frage nicht Frage für Frage.

- Website (Adresse), Sprache, Zweck der Website, Bauart (`gecodet` oder `CMS: <Name>`), ob es ein Shop ist (`ja`/`nein`).
- Freigabe durch (wer gibt Seiten frei), Korrekturleser (Name oder `keiner`), Ohne Freigabe erlaubt (Vorgabe `Title, Meta-Description, Alt-Texte`, oder `nichts`).
- Veröffentlichen: Vorgabe `Nutzer` (der Nutzer veröffentlicht selbst); alternativ `Skill`.
- Werkzeuge: Zugang zur Search Console (siehe 2.) und weitere Werkzeuge.
- Hausregeln: Schreibweisen, Marke, Stil, verbotene Begriffe. Vorgabe `keine besonderen`.
- Verbotene Vermerke: Vorgabe `bitte prüfen, automatisch erstellt, KI-generiert`. Solche Vermerke dürfen nie in Texten, Mails oder Protokollen für Dritte stehen.

## 2. Search Console

Die Search Console ist Pflicht. Frage den Zugang ab.

Fehlt er, richte ihn mit dem Nutzer ein: Property anlegen, Inhaberschaft per
HTML-Meta-Tag oder HTML-Datei bestätigen. Bei gecodeten Seiten bereitest du
die Änderung (Meta-Tag oder Datei) im Repo auf dem Zweig `seo/einrichtung` vor; der
Nutzer veröffentlicht sie.

Ohne Search Console endet die Einrichtung mit diesem offenen Punkt. Es gibt
dann kein Durchgang und keine Prüfung von Seiten.

Zugriff auf die Zahlen:
- Ist ein Search-Console-Werkzeug (MCP) vorhanden, nutze es und trage `MCP: <Name>` ein.
- Sonst verlangst du einen Export und trägst `Export` ein. Anleitung für den Nutzer: Search Console, Leistung, Suchergebnisse; nach der Seite filtern (Seitenfilter exakt auf die vollständige Seiten-URL; "URL enthält" fasst Unterseiten mit und gilt für Einzelseiten nicht; Ausgangs- und Nachmessung mit identischem Filter); Zeitraum wählen; Klicks, Impressionen und Position einschalten; Reiter Suchanfragen für die Suchbegriffe; als CSV exportieren oder die Tabelle einfügen.
- Das Plugin hat keinen eigenen Google-Zugang und baut keinen.

## 3. Branchenrecht

Recherchiere anhand von Zweck und Thema der Website, welche rechtlichen
Vorgaben für Inhalte gelten könnten. Nutze nur offizielle Quellen
(Gesetzestexte, Behörden). Ergänzend gilt der Abschnitt `## Recht` und, bei
Shops, `## Nur für Shops` im Leitfaden (`leitfaden.md`).

Lege dem Nutzer jede Regel mit ihrer Quelle zur Bestätigung vor und nenne
dazu den Satz: "Das ersetzt keine Rechtsberatung."

- Bestätigtes kommt als Rechtszeile in `seo/hausregeln.md` unter `## Recht`: `- <Regel> (Quelle: <URL>, geprüft <TT.MM.JJJJ>, bestätigt durch Nutzer)`.
- Was sich nicht belegen lässt oder der Nutzer nicht bestätigt, kommt als offener Punkt: `- offen: <Frage> (gesucht in: <Quellen>)`.
- Keine Regel ohne offizielle Quelle und ohne Bestätigung.

## 4. Fakten über das eigene Angebot

Frage die Fakten ab, die in Texten vorkommen dürfen (Leistungen, Preise,
Lieferzeiten, Zertifikate und Ähnliches). Trage nur ein, was eine Quelle hat:
`- <Aussage> (Quelle: <Quelle>, Stand <TT.MM.JJJJ>)`. Ohne Quelle wird
nichts eingetragen; frage stattdessen nach der Quelle.

## 5. Dateien anlegen

Kopiere die Dateien aus `vorlagen/` nach `seo/` und fülle sie:
`einstellungen.md` (mit `Eingerichtet am`), `hausregeln.md` (die Antworten zu
Hausregeln unter `## Stil und Inhalt`, bei `keine besonderen` bleibt der
Abschnitt leer), `fakten.md`, `protokoll.md`. Committe sie im Projekt; bei
Projekten mit Repo auf dem Zweig `seo/einrichtung`, nicht auf dem Hauptzweig.
Sage dem Nutzer, dass er den Zweig zusammenführen soll. Bis dahin liest der
Ablauf die Dateien von diesem Zweig (siehe `SKILL.md`), eine neue Einrichtung
gibt es deshalb nicht.
