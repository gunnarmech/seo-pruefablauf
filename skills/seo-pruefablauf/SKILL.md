---
name: seo-pruefablauf
description: "Use when a page of the user's website is to be rewritten, revised, newly built or checked for SEO, or when asking whether a page is done or has worked, also when only the plan or the way of working is asked for (load it first, before describing anything): Seite einer Website überarbeiten, neu bauen oder auf SEO prüfen, Protokoll und Nachkontrolle nach Zahlen, auch bei der Frage, ob eine Seite fertig ist oder gewirkt hat."
---

# SEO-Prüfablauf

Ein Durchgang pro Seite, von Bestand bis Einbau, mit klarem Ende. Ob eine Seite fertig ist, entscheidet die einmalige Prüfung in Schritt 5. Ob sie wirkt, entscheiden Zahlen Wochen später (Schritt 1), nie eine neue Prüfrunde.

Inhaltliche Regeln stehen nur im Leitfaden [leitfaden.md](leitfaden.md) in diesem Verzeichnis. Hier steht der Ablauf. Die meisten Punkte dort sind Grundsätze mit Abwägung: Fehlt eigene Erfahrung, nichts erfinden, sondern anders lösen und die Abweichung kurz mit Grund nennen.

Dateien des Projekts, alle im Ordner `seo/` des Projekts des Nutzers: `einstellungen.md`, `hausregeln.md`, `fakten.md`, `protokoll.md`. Die Schlüssel in `einstellungen.md` (`Freigabe durch`, `Korrekturleser`, `Ohne Freigabe erlaubt`, `Veröffentlichen`, `Bauart`, `Shop`, `Search Console`, `Weitere Werkzeuge`, `Verbotene Vermerke`) bestimmen den Ablauf unten.

## Vor Schritt 1

- **Dateien lesen:** Sieh zuerst nach, ob `seo/einstellungen.md` existiert, und lies vorhandene Dateien aus `seo/` (`einstellungen.md`, `hausregeln.md`, `fakten.md`, `protokoll.md`). Das ist Lesen und gehört auch dann zum Vorgehen, wenn nichts ausgeführt, eingebaut oder gesendet werden soll.
- **Einrichtung:** Fehlt `seo/einstellungen.md`, lies [einrichtung.md](einrichtung.md) und gehe sie vor allem anderen durch: eine einzige Nachricht mit allen Fragen, jede mit Vorgabe (u. a. `Veröffentlichen: Nutzer`), die Search Console als Pflicht, dann die Rechtsrecherche mit offiziellen Quellen und dem Satz "Das ersetzt keine Rechtsberatung". Die Kurzfassung ersetzt `einrichtung.md` nicht: lies die Datei selbst, bevor du die Einrichtung beschreibst oder ausführst. Fehlt die Search Console (kein Zugang, kein Export) oder lehnt der Nutzer sie ab, gibt es keinen Durchgang und keinen Entwurf. Biete dann an, den Zugang gemeinsam einzurichten (Property anlegen, Inhaberschaft bestätigen, Export), und nenne die Einrichtung als offenen Punkt.
- **Sicherheitsnetz Aktualität:** Abschnitt `## Auffrischen` im Leitfaden lesen und gegen den Stand prüfen: Status-Dashboard https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history und Changelog https://developers.google.com/search/updates. Steht dort Neueres, die betroffene offizielle Seite für diesen Durchgang direkt lesen und dem Nutzer sagen, dass der Leitfaden veraltet ist. Die Plugin-Dateien nicht ändern, das tut nur der Herausgeber.
- **Rechtszeilen:** Trägt eine Rechtszeile in `seo/hausregeln.md` ein `geprüft`-Datum, das älter als zwölf Monate ist, schlage eine erneute Prüfung an der Quelle vor und nenne die Zeilen. Geändert wird nichts ohne Bestätigung des Nutzers.

## Harte Grenzen (ohne Abwägung)

Spam-Richtlinien, Recht (soweit in `seo/hausregeln.md` belegt), falsche oder unbelegte Fakten, Hausregeln. Belegt heißt: Aussagen über das eigene Angebot (Leistungen, Preise, Mengen, Versand, Herkunft, Prüfungen) nur durch `seo/fakten.md`; allgemeine Fachaussagen durch eine im Text genannte, verlinkte Fachquelle (z. B. PubMed, Cochrane, zuständige Behörden). "Studien zeigen ..." ohne genannte Quelle bleibt unbelegt und ist Muss. Alles andere wird abgewogen. An Dritte wird nie selbst gesendet. Nach außen steht kein Vermerk aus `Verbotene Vermerke`.

## Ablauf

**Schritt 1: Nachkontrolle zuerst.** Im Protokoll Seiten suchen, die seit mindestens vier Wochen live sind. Ihre Zahlen der 28 Tage ab Livedatum mit den Ausgangszahlen (letzte 28 Tage vor der Änderung) vergleichen. Schwach ist eine Seite, die weder bei Klicks noch bei Impressionen noch bei der durchschnittlichen Position besser ist. Schwache Seiten gehen mit Zahlen als Vorschlag an den Nutzer und verdrängen nie die beauftragte Seite. Gut laufende nicht anfassen. Neue Seiten ohne Ausgangszahlen nur auf Indexierung und erste Suchbegriffe prüfen. Ergebnis in die Spalte "Ergebnis" eintragen.
Zeilen mit Status `wartet auf Veröffentlichung` prüfen: Ist die Änderung live (Live-Seite gegen die Änderung vergleichen, bei gecodeten Seiten die Zusammenführung im Repo prüfen), Zeile aktualisieren: Status `live`, Datum = Livedatum, Ausgangszahlen der 28 Tage davor neu ziehen, Nachkontrolle ab Livedatum plus vier Wochen. Ist sie nicht live, einmal beim Nutzer nachfragen, danach nicht mehr.

**Schritt 2: Bestand erheben.** Live-Seite, Search-Console-Zahlen der Seite und ihrer Suchbegriffe (letzte drei Monate), echte Google-Ergebnisseite. Klären, ob schon eine andere eigene Seite für das Thema zuständig ist. Vorschläge erst danach, nie für Dinge, die die Seite schon hat.

**Schritt 3: Kurzbriefing.** Suchbegriff, Erwartung des Suchenden, zuständige Seite, eigenes Material (Erfahrung, Fotos, Daten, Kundenfragen, Herstellerangaben). Fehlt Material, wird das gesagt statt herbeigeschrieben.

**Schritt 4: Entwurf.** Text, `<title>`, Meta-Description, Alt-Texte, strukturierte Daten, als Datei außerhalb der Website. `seo/hausregeln.md` und `seo/fakten.md` vorher lesen. Fakten begrenzen, was behauptet werden darf; sie sind keine Liste zum Einbauen. Ohne belegbaren Fakt: Aussage weglassen oder vorsichtig formulieren.

**Schritt 5: Prüfung in einem Durchgang.** Der Schreiber prüft nie selbst. Prüfer starten mit `subagent_type: "general-purpose"`, `model: "opus"`; als Prompt dient [pruefer-auftrag.md](pruefer-auftrag.md), gefüllt: `{LEITFADEN_PFAD}` (absoluter Pfad aus dem Basisverzeichnis dieses Skills plus `leitfaden.md`), `{DATEN_PFAD}` (absoluter Pfad zu `seo/` im Projekt), `{SEITE_URL}` (bei einer neuen Seite die geplante URL, markiert als "noch nicht live"; der Prüfer ruft sie dann nicht ab), `{ENTWURF_PFAD}`, `{BRIEFING}`, `{NACHPRUEFUNG}` leer.
- Der Prüfer liefert `## Muss` und `## Abwägen`. Alle Muss-Punkte beheben.
- Jeden Abwägen-Punkt selbst entscheiden, mit kurzem Grund für die Notiz an den Nutzer. Dafür gibt es keine weitere Prüfung.
- Danach höchstens eine Nachprüfung: derselbe Auftrag, `{NACHPRUEFUNG}` = (a) Liste der früheren Muss-Stellen, (b) Pfad der erstgeprüften Fassung zum Vergleich. Der Prüfer vergleicht beide Fassungen und prüft jede geänderte Stelle nur gegen die harten Grenzen; Abwägen bleibt geschlossen (`- keine`). Dann Schluss, keine neue Runde über alles.
- Bleibt nach der Nachprüfung ein Muss-Punkt offen, wird nicht eingebaut. Die Stelle wird behoben oder gestrichen; der Nutzer entscheidet nur, ob gestrichen wird. Kein weiterer Prüfdurchgang.

**Schritt 6: Freigabe.** Freigabe durch die Person in `Freigabe durch`. Sie bekommt den Text und eine kurze Notiz, was wo abgewogen wurde; sie soll nicht Korrektur lesen müssen.
- Ist ein `Korrekturleser` eingetragen (nicht `keiner`), bekommt er nach der Freigabe einen Entwurf zum Lesen. Du sendest ihn nicht, der Nutzer gibt ihn weiter. Bis dahin steht die Seite im Protokoll auf `wartet auf Korrektur`, ohne Frist. Reine Korrekturen (Tippfehler, Formulierung) direkt einbauen. Inhaltliche Änderungen (neue Aussagen, Fakten des Angebots) nur durch die Nachprüfung nach Schritt 5 (Vergleich mit der freigegebenen Fassung, nur harte Grenzen), nicht erneut zur Freigabe.
- `Ohne Freigabe erlaubt` (z. B. Title, Meta-Description, Alt-Texte) darf nach bestandener Prüfung ohne Freigabe eingebaut werden, nur dafür. Im Protokoll steht dann `ohne Freigabe`, und die Schlusszeile nennt es.
- Nie selbst an Dritte senden, auch nicht an den Korrekturleser: nur Entwürfe.

**Schritt 7: Einbau und Protokoll.** Je nach `Bauart`:
- **gecodet:** Dateien ändern, lokal prüfen (Build oder lokaler Server, falls vorhanden), auf einem eigenen Zweig committen. Veröffentlicht der Nutzer (`Veröffentlichen: Nutzer`), ist hier Schluss; die Protokollzeile bekommt den Zweig mit und den Status `wartet auf Veröffentlichung`. Nur bei `Veröffentlichen: Skill` führst du die Veröffentlichung selbst aus und setzt `live`. Nach dem Livegang den Rich-Results-Test auf die Live-Seite laufen lassen.
- **CMS: <Name>:** über die vom Nutzer genannte Schnittstelle oder Oberfläche einbauen; kein selbst erfundener Weg. Ist keiner genannt, fragen. Danach Live-Stand mit dem Rich-Results-Test prüfen.

Dann eine Zeile ins Protokoll: Datum, URL, Änderung, Freigabe (Name, `ohne Freigabe`), Status (`live`, `wartet auf Veröffentlichung`, `wartet auf Korrektur`), Klicks, Impressionen, Position (jeweils die letzten 28 Tage vor der Änderung), Top-Suchbegriffe, Nachkontrolle ab (mindestens vier Wochen nach Livegang). Keine Erinnerung oder Routine, solange der Nutzer keine verlangt.

## Werkzeuge

| Zweck | Werkzeug |
|---|---|
| Ist-Stand, Suchanfragen, Nachkontrolle (Pflicht) | Google Search Console. Zahlen über das unter `Search Console` eingetragene Werkzeug (`MCP: <Name>`). Bei `Export` sagst du je Schritt genau, was der Nutzer exportiert: Seite, Zeitraum, Klicks, Impressionen, Position, Suchanfragen |
| Technik | PageSpeed Insights, Rich-Results-Test, URL-Prüfung der Search Console |
| Zusätzlich, falls unter `Weitere Werkzeuge` eingetragen | Bing Webmaster Tools, Keyword-Werkzeuge |
| Fachquellen | allgemein, z. B. PubMed, Cochrane, zuständige Behörden |

Eigenes Skript nur, wenn kein Werkzeug geht, und das dann ausdrücklich sagen.

## Schlussbericht

Der Text (zur Freigabe oder als Stand), die Abwägungsnotiz (was wo entschieden wurde, mit Grund), Vorschläge aus Schritt 1 mit Zahlen, offene Punkte (auch ein veralteter Leitfaden, auffällige Rechtszeilen), und eine Zeile mit allen Änderungen, die ohne Freigabe eingebaut wurden (oder "keine"). Weggelassenes wird benannt.

## Typische Fehler

- Mehr als eine Prüfrunde starten, oder die Nachprüfung auf neue Themen ausdehnen.
- Fehlende Fakten oder fehlende Erfahrung als Mangel behandeln und mit Füllsätzen stützen.
- Vorschläge machen, bevor der Bestand erhoben ist.
- Ohne Search Console einen Durchgang beginnen.
- Plugin-Dateien ändern, weil der Leitfaden veraltet ist.
