# SEO-Prüfablauf

Ein Claude-Code-Plugin für den SEO-Prüfablauf einer Website, von Bestand bis Einbau. Es führt jede Seite in genau einem Durchgang: Bestand erheben, Entwurf schreiben, einmal unabhängig prüfen lassen, freigeben, einbauen. Ob die Seite gewirkt hat, entscheiden Zahlen aus der Search Console Wochen später, nicht eine weitere Prüfrunde.

## Installation

```
/plugin marketplace add gunnarmech/seo-pruefablauf
/plugin install seo-pruefablauf@seo-pruefablauf
```

Updates später mit `/plugin update`.

## Voraussetzung: Google Search Console

Die Search Console ist Pflicht. Ohne sie gibt es keinen Durchgang. Gibt es für die Website noch keine Property, richtet der Skill sie mit dir ein. Für den Zugriff auf die Zahlen kannst du optional ein kostenloses Search-Console-Werkzeug (MCP-Server) für Claude einbinden; das Plugin bringt keins mit und baut keinen eigenen Google-Zugang. Ohne Werkzeug exportierst du die Zahlen aus der Search Console, der Skill sagt dir je Schritt genau, was du brauchst.

## Einrichtung

Beim ersten Aufruf in einem Projekt fehlt `seo/einstellungen.md`. Der Skill stellt dann alle Fragen auf einmal (Website, Zweck, Bauart, Freigabe, Search Console, Verbotene Vermerke), recherchiert mit dir das Recht deiner Branche an offiziellen Quellen, fragt Fakten über dein Angebot ab und legt die Dateien unter `seo/` an. Das ersetzt keine Rechtsberatung.

## Der Ablauf in sieben Schritten

1. Nachkontrolle: frühere Änderungen nach vier Wochen anhand der Zahlen bewerten.
2. Bestand erheben: Live-Seite, Search-Console-Zahlen, Suchbegriffe, zuständige Seite.
3. Kurzbriefing: Suchbegriff, Erwartung des Suchenden, eigenes Material.
4. Entwurf: Text, Title, Meta-Description, Alt-Texte, strukturierte Daten.
5. Prüfung: ein unabhängiger Prüfer, höchstens eine Nachprüfung, dann Schluss.
6. Freigabe nach deinen Einstellungen, optional mit Korrekturleser.
7. Einbau und Protokollzeile, bei gecodeten Seiten auf eigenem Zweig.

## Was in `seo/` liegt

- `einstellungen.md`: deine Antworten aus der Einrichtung.
- `hausregeln.md`: Stil, Wortwahl, Verbotenes und Rechtsregeln mit Quelle und Prüfdatum.
- `fakten.md`: Aussagen über dein Angebot, jeweils mit Quelle.
- `protokoll.md`: eine Zeile je geänderter Seite, mit Ausgangszahlen und Nachkontrolle.

## Lizenz

MIT, siehe `LICENSE`.
