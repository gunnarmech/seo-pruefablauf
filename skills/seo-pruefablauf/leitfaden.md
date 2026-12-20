# Leitfaden für Suchmaschinen-Optimierung nach Google

Stand: 20.12.2026

Zusammengefasst aus den offiziellen Seiten von Google Search Central, Google Search Console, Google Merchant Center und web.dev. Jede inhaltliche Aussage hängt an einer dort gelesenen Seite; die Quellen stehen unten. Was sich nicht belegen ließ, steht nicht darin. Wo ein Satz eine Folgerung dieses Leitfadens ist und keine Aussage der Quelle, steht das dabei.

## Wie dieser Leitfaden gemeint ist

Die meisten Punkte sind Grundsätze, keine Pflichtfelder. Sie gelten im Normalfall. Passt einer auf eine Seite nicht, wird abgewogen und bestmöglich gelöst, nicht auf Krampf erfüllt. Beispiel: Gibt es zu einem Thema keine eigene Erfahrung, wird keine erfunden. Google nennt erfundene Autorenprofile und falsche Qualifikationen ausdrücklich eine Täuschung (siehe "Selbstprüfung für jede Seite"); erfundene Erfahrung vermeidet dieser Leitfaden aus derselben Überlegung, das ist seine Folgerung und keine Aussage der Quelle. Dann trägt die Seite durch anderes, etwa saubere Quellen, eine klare Einordnung oder eigene Daten. Eine erzwungene Erfüllung ist meist schlechter als eine ehrliche Lücke.

Hart sind nur diese Bereiche, dort wird nicht abgewogen:

- die **Spam-Richtlinien** von Google,
- das **Recht**, soweit es in den Hausregeln des Projekts mit Quelle festgehalten ist,
- **falsche oder unbelegte Fakten**,
- die **Hausregeln** des Projekts.

Hausregeln und geprüfte Fakten stehen im Projekt in `seo/hausregeln.md` und `seo/fakten.md`. Dieser Leitfaden ersetzt sie nicht.

Wer von einem Grundsatz abweicht, nennt die Abweichung kurz mit Grund, damit sie bei der Prüfung nachvollziehbar ist.

## Auffrischen

Dieser Leitfaden ist veraltet, wenn eines davon zutrifft:

- Im Status-Dashboard steht ein Ranking-Update, das nach dem 16.12.2026 angekündigt wurde oder begonnen hat (am 20.12.2026 geprüft: das jüngste ist das January 2027 core update, am 16.12.2026 vorangekündigt, ohne Startdatum): https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history
- Im Changelog der Dokumentation stehen Einträge nach dem 11.12.2026 (am 20.12.2026 geprüft: keine; eingearbeitet wurden die Einträge vom 01.12. und 02.12. zu generativer KI und den Search-Console-Berichten sowie vom 24.11. zum Feedback zu Ranking-Updates; die übrigen Einträge seit dem 26.10. betreffen Themen, die dieser Leitfaden nicht behandelt): https://developers.google.com/search/updates
- Der Stand ist älter als drei Monate (Regel dieses Leitfadens, keine Aussage von Google).

Diesen Leitfaden frischt nur der Herausgeber auf. Ist er veraltet, nennt der Skill das als offenen Punkt und liest für den Durchgang die betroffene offizielle Seite direkt.

## Letzte Ranking-Updates

Nach dem Status-Dashboard (Zeiten dort in US/Pacific; Beginn und Dauer wie angezeigt):

| Update | Beginn | Dauer laut Dashboard |
|---|---|---|
| January 2027 core update | 16.12.2026 | Information (vorangekündigt für Januar 2027, ohne Startdatum) |
| December 2026 spam update | 08.12.2026 | 1 Tag 4 Std. |
| December 2026 core update | 24.11.2026 | 23 Tage 19 Std. (Ankündigung am 24.11.; laut Dashboard-Eintrag veröffentlicht am 02.12.2026, abgeschlossen am 18.12.2026) |
| November 2026 core update | 10.11.2026 | 13 Tage 20 Std. |
| September 2026 spam update | 24.09.2026 | 13 Tage 16 Std. |
| August 2026 spam update | 18.08.2026 | 2 Tage 16 Std. |
| June 2026 spam update | 24.06.2026 | 2 Tage 1 Std. |
| May 2026 core update | 21.05.2026 | 11 Tage 21 Std. |
| March 2026 core update | 27.03.2026 | 12 Tage 4 Std. |
| March 2026 spam update | 24.03.2026 | 19 Std. 30 Min. |
| February 2026 Discover update | 05.02.2026 | 21 Tage 17 Std. |
| December 2025 core update | 11.12.2025 | 18 Tage 2 Std. |

Google nennt Core Updates "significant, broad changes" mit dem Zusatz "several times a year" und kündigt sie an. Kleinere Core Updates laufen laut Changelog-Eintrag vom 09.12.2025 laufend.

Zum January 2027 core update schreibt Google bei der Vorankündigung vom 16.12.2026: "improving how our systems evaluate content, including freshness, especially when people ask longer, more complex questions"; es gilt für alle Orte und Sprachen.

## Umgang mit einem Core Update

1. Warten, bis das Update als abgeschlossen gilt.
2. Danach mindestens eine volle Woche warten. Dann in der Search Console diese Woche mit der Woche vor Beginn des Updates vergleichen, getrennt nach Suchtypen (Web, Bilder, Video, News).
3. Top-Seiten und Top-Suchanfragen ansehen: Ist der Verlust klein oder groß?
   - Kleiner Verlust (Beispiel von Google: Position 2 auf 4): nichts Drastisches tun; Google rät sogar davon ab, Inhalte anzufassen, die gut laufen.
   - Großer Verlust (Beispiel: Position 4 auf 29): eine tiefere Prüfung der ganzen Website mit den Fragen aus "Selbstprüfung für jede Seite", auch durch Vertrauenspersonen ohne Bezug zur Website.
4. Keine Schnellreparaturen. Löschen von Inhalten ist laut Google das letzte Mittel.
5. Es kann Monate dauern, bis die Systeme eine Verbesserung bestätigen. Zeigt sich nach einigen Monaten nichts, kann das heißen, dass erst das nächste Core Update wirkt. Eine Garantie gibt es nicht.
6. Rückmeldung an Google (seit 24.11.2026): In der Search Console über "Submit Feedback", mit dem Hashtag des Updates (Beispiel von Google: `#NovemberCoreUpdate2026`; zu finden im letzten Eintrag der Ankündigung im Status-Dashboard, der den Abschluss bestätigt). Google wertet die Rückmeldungen gesammelt aus; sie führen laut Google nicht zu manuellen Änderungen am Ranking einzelner URLs.

## Umgang mit einem Spam-Update

SpamBrain ist Googles KI-gestütztes System gegen Spam; es wird von Zeit zu Zeit verbessert, damit es Spam besser und neue Spam-Arten erkennt. Seiten, die nach einem Spam-Update eine Veränderung sehen, sollen die Spam-Richtlinien prüfen. Verstoßende Seiten können niedriger ranken oder gar nicht mehr erscheinen.

1. Zeitlich prüfen: Fällt der Verlust in ein Spam-Update laut Dashboard?
2. Die Website gegen die Spam-Richtlinien (siehe unten) durchgehen, auch auf Dinge, die Dritte verursacht haben können (Nutzerinhalte, gekaufte Links).
3. Verstöße beheben.
4. Geduld: Änderungen können helfen, wenn die automatischen Systeme über einen Zeitraum von Monaten lernen, dass die Website die Richtlinien einhält.
5. Sonderfall Link-Spam: Entfernt Google die Wirkung von Spam-Links, ist der damit erzeugte Vorteil weg und nicht zurückzugewinnen. Bei einem Link-Spam-Update bringen Änderungen unter Umständen keine Verbesserung.

## Manuelle Maßnahmen

Eine manuelle Maßnahme verhängt ein Mensch bei Google. Bei einer Maßnahme meldet Google sich im Bericht "Manuelle Maßnahmen" und im Nachrichtencenter der Search Console. Den Bericht gelegentlich ansehen, nicht nur bei Verlusten (Folgerung dieses Leitfadens).

- Arten (Überschriften aus der Hilfeseite): Back button hijacking, Site abused with third-party spam, User-generated spam, Spammy free host, Structured data issue, Unnatural links to your site, Unnatural links from your site, Thin content with little or no added value, Cloaking and/or sneaky redirects, Major spam problems, Cloaked images, Hidden text and/or keyword stuffing, AMP content mismatch; dazu Verstöße gegen die Richtlinien für News und Discover.
- Antrag auf erneute Überprüfung: das Problem auf **allen** betroffenen Seiten beheben; Teilkorrekturen bringen laut Google keine teilweise Rückkehr in die Suche. Dann "Überprüfung beantragen" mit genauer Beschreibung des Qualitätsproblems, der unternommenen Schritte und des Ergebnisses.
- Die Seiten müssen für Google erreichbar sein: kein Login, keine Bezahlschranke, nicht per robots.txt oder `noindex` gesperrt. Zum Testen die URL-Prüfung nutzen.
- Dauer: meist einige Tage oder Wochen, bei Link-Anträgen kann es länger dauern. Google bestätigt Eingang und Abschluss per E-Mail. Nicht erneut einreichen, bevor die Entscheidung da ist.
- Spam-Meldungen: Google kann Meldungen (search quality user reports) nutzen, um manuelle Maßnahmen zu verhängen (Changelog 14.04.2026, präzisiert 23.04.2026).
- Site-Reputation-Richtlinie im Europäischen Wirtschaftsraum (EWR), seit 30.08.2026: Dort wirkt die manuelle Maßnahme für Nutzer im EWR nicht; die betroffenen Seiten können stattdessen getrennt von der Hauptdomain eingestuft werden. Außerhalb des EWR wirkt sie direkt auf die betroffenen Seitenbereiche. Berechtigte Websites können nach einem Überprüfungsantrag zusätzlich ein Schlichtungsverfahren nutzen (Link zum Anbieter steht im Blogbeitrag).

## Vor dem Schreiben: Suchintention und Zuständigkeit

- **Was erwartet der Suchende?** Die Richtlinien für Search Quality Rater unterscheiden vier Suchabsichten: Know (Information), Do (etwas erledigen, kaufen, herunterladen), Website (eine bestimmte Seite) und Visit-in-person (Besuch vor Ort). Die Seite folgt der Absicht der Suchanfrage, nicht der Form, die uns lieber wäre (Folgerung dieses Leitfadens). Die Richtlinien sind laut Google kein Ranking-Leitfaden und ihre Bewertungen beeinflussen das Ranking nicht direkt.
- **Wer ist die Zielgruppe?** Google fragt, ob es ein bestehendes oder beabsichtigtes Publikum gibt, das den Inhalt nützlich fände, wenn es direkt auf die Website kommt, und ob die Website einen Hauptzweck hat.
- **Welche Seite ist zuständig?** Google wählt pro Inhalt eine einzige URL (die kanonische). Doppelte Inhalte sind kein Verstoß gegen die Spam-Richtlinien, laut Starter-Guide aber ineffizient: Suchmaschinen können Crawling-Aufwand auf URLs verschwenden, die niemanden interessieren. Gibt es schon eine passende Seite, wird sie verbessert statt eine zweite anzulegen (Folgerung dieses Leitfadens).
- **Was haben wir Eigenes?** Googles Frage dazu: Zeigt der Inhalt Erfahrung und Tiefe aus erster Hand, etwa weil man ein Produkt tatsächlich benutzt oder einen Ort besucht hat? Gibt es nichts Eigenes, siehe "Wie dieser Leitfaden gemeint ist". Bleibt eine Seite ohne jeden eigenen Beitrag, ehrlich fragen, ob es sie braucht (Folgerung aus Googles "Why"-Frage).

## Schreiben (Faustregeln)

- Gut lesbar gliedern: lange Inhalte in Absätze und Abschnitte teilen, Überschriften zur Orientierung setzen. Eine ideale Anzahl an Überschriften gibt es laut Google nicht.
- Keine Wortzahl als Ziel. Laut Google gibt es keine Mindest- oder Höchstwortzahl und Google bevorzugt keine Länge.
- Keine fremden Quellen nur kopieren oder umschreiben; wer sich auf andere Quellen stützt, ergänzt erheblichen Mehrwert und Originalität.
- Vertrauen aufbauen durch klare Quellenangaben, erkennbare Expertise und Hintergrund zu Autor und Herausgeber (Autorenseite, Über-uns-Seite). Beim Verlinken nur Quellen nehmen, denen man vertraut.
- Autor klar nennen, wo Leser es erwarten. Bei YMYL-Themen zählt, ob ein Fachkundiger den Text geschrieben oder geprüft hat.
- Titel und Hauptüberschrift beschreiben den Inhalt, ohne zu übertreiben oder zu schocken.
- Das Datum einer Seite nicht ändern, solange sich der Inhalt nicht wesentlich geändert hat. Nicht massenhaft Inhalte ergänzen oder löschen, nur um "frisch" zu wirken.

## Selbstprüfung für jede Seite

Die Fragen stammen von Googles Seite zu hilfreichen Inhalten. Sie sind ein Prüfraster, kein Punktesystem. Nicht jede muss mit Ja beantwortet werden; entscheidend ist das Gesamtbild.

Inhalt und Qualität:
- Bietet der Inhalt eigene Informationen, Berichterstattung, Recherche oder Analyse?
- Beschreibt er das Thema substanziell, vollständig oder umfassend?
- Bietet er Einsichten oder interessante Informationen über das Offensichtliche hinaus?
- Falls er auf anderen Quellen beruht: Vermeidet er bloßes Kopieren oder Umschreiben und bringt erheblichen zusätzlichen Wert?
- Fasst Hauptüberschrift oder Titel den Inhalt beschreibend zusammen und vermeidet Übertreibung und Schockeffekt?
- Würde man die Seite als Lesezeichen speichern, weitergeben oder empfehlen?
- Würde man den Inhalt in einem gedruckten Magazin, Lexikon oder Buch erwarten?
- Bietet er erheblichen Mehrwert im Vergleich zu anderen Seiten in den Suchergebnissen?
- Gibt es Rechtschreib- oder Stilfehler; wirkt er sorgfältig oder hastig gemacht?
- Wird er massenhaft produziert, an viele Ersteller ausgelagert oder über ein großes Netz von Websites verteilt, sodass einzelne Seiten wenig Sorgfalt bekommen?

Expertise:
- Wirkt die Darstellung vertrauenswürdig (klare Quellen, erkennbare Expertise, Hintergrund zu Autor und Website, Autorenseite, Über-uns-Seite)?
- Käme jemand, der die Website recherchiert, zum Eindruck, sie sei gut angesehen oder eine anerkannte Stimme zum Thema?
- Ist der Inhalt von jemandem geschrieben oder geprüft, der das Thema nachweislich gut kennt?
- Enthält er leicht überprüfbare Sachfehler?

Für Menschen gemacht (Ja ist gut):
- Gibt es ein Publikum, das den Inhalt nützlich fände, wenn es direkt auf die Website käme?
- Zeigt der Inhalt Erfahrung und Tiefe aus erster Hand? Falls es keine gibt: nichts erfinden, die Seite anders stark machen.
- Hat die Website einen Hauptzweck oder Schwerpunkt?
- Hat der Leser danach genug gelernt, um sein Ziel zu erreichen, und ein zufriedenstellendes Erlebnis?

Warnsignale (Ja ist schlecht):
- Hauptsächlich gemacht, um Besuche aus Suchmaschinen zu gewinnen?
- Viele Inhalte zu vielen Themen in der Hoffnung, dass irgendetwas rankt?
- Umfangreiche Automatisierung über viele Themen?
- Hauptsächlich Zusammenfassung dessen, was andere sagen, ohne viel Mehrwert?
- Nur über etwas geschrieben, weil es im Trend liegt?
- Muss der Leser danach noch einmal suchen, um bessere Informationen zu finden?
- Auf eine Wortzahl hin geschrieben, weil Google angeblich eine bevorzugt? (Nein.)
- Nischenthema ohne echte Expertise, nur wegen des Suchverkehrs?
- Antwort auf eine Frage versprochen, die keine Antwort hat (etwa ein Erscheinungsdatum, das nicht bestätigt ist)?
- Datum geändert, ohne den Inhalt wesentlich zu ändern?
- Massenhaft Inhalte ergänzt oder gelöscht, weil man glaubt, die Website wirke dadurch "frisch"? (Das hilft laut Google nicht.)

Wer, wie, warum:
- **Wer:** Seiten tragen eine Autorenzeile, wo man sie erwartet; die Autorenzeile führt zu Hintergrundinformationen. Keine erfundenen Autorenprofile, keine KI-Porträts, keine falschen Qualifikationen: Google nennt das Täuschung und ein Zeichen für eine minderwertige Seite.
- **Wie:** Erklären, wie ein Inhalt entstand. Bei Produkttests: wie viele Produkte getestet wurden, mit welchem Ergebnis und wie, mit Belegen wie Fotos. Bei Automatisierung oder KI: Offenlegung und Hintergrund, wo Leser sie vernünftigerweise erwarten.
- **Warum:** Der Inhalt entsteht hauptsächlich, um Menschen zu helfen. Wird er hauptsächlich gemacht, um Suchbesuche anzulocken, passt er nicht zu dem, was Googles Systeme belohnen; mit Automatisierung zur Ranking-Manipulation erzeugt, ist er ein Verstoß gegen die Spam-Richtlinien.

## KI-Texte und KI-Bilder

- Generative KI kann bei der Recherche und beim Strukturieren eigener Inhalte nützlich sein. Viele Seiten mit generativer KI ohne Mehrwert für Nutzer können gegen die Spam-Richtlinie zu "scaled content abuse" verstoßen; diese gilt laut Google, "no matter how it's created".
- Generative Modelle rufen keine Fakten ab, sondern sagen wahrscheinliche Wortfolgen voraus. Deshalb jeden KI-Inhalt vor der Veröffentlichung von Hand auf Richtigkeit prüfen, auch `<title>`, Meta-Description, strukturierte Daten und Alt-Texte, die in der Suche erscheinen können.
- Offenlegen, wie ein Inhalt entstand, ist eine Empfehlung ("consider"), keine Pflicht für die Suche: bei automatisch erzeugten Inhalten Hintergrund zur Automatisierung geben und Bildmetadaten ergänzen. Für Shops gelten zusätzliche Regeln, siehe "Nur für Shops".

## AI Overviews und AI Mode

- Für AI Overviews und AI Mode gibt es laut Google keine zusätzlichen Anforderungen und keine besonderen Optimierungen; die bewährten SEO-Verfahren bleiben maßgeblich. Optimierung für generative KI-Suche ist laut Googles Leitfaden Optimierung der Sucherfahrung und damit weiter SEO. "AEO" und "GEO" sind die Kürzel für "answer engine optimization" und "generative engine optimization".
- Voraussetzung: Die Seite ist indexiert und darf mit Snippet in der Google-Suche erscheinen. Zusätzlich muss die Website laut Googles Leitfaden in der Search Console in "Search generative AI features" einbezogen sein (Standard, siehe unten).
- Nicht nötig, laut Google ohne Wirkung auf Sichtbarkeit und Ranking: llms.txt und andere maschinenlesbare KI-Dateien (die Google Search ignoriert), Inhalte in winzige Stücke zerlegen, spezielles schema.org-Markup. Strukturierte Daten sind für generative KI-Suche nicht erforderlich. Eine ideale Seitenlänge gibt es nicht.
- Unechte "Erwähnungen" im Netz zu suchen ist laut Google weniger hilfreich, als es scheint.
- Inhalte schaffen, die nicht austauschbar sind. "Commodity content" (Googles Beispiel: "7 Tips for First-Time Homebuyers") beruht oft auf Allgemeinwissen, das von jedem stammen könnte; nicht nur wiederholen, was andere schon gesagt haben oder ein generatives Modell leicht erzeugen könnte.
- Keine Seiten für jede Fragevariante anlegen, wenn das vor allem dazu dient, Rankings oder generative KI-Antworten zu manipulieren: Das verstößt laut Google gegen die Spam-Richtlinie zu scaled content abuse.
- Messung: Klicks, Impressionen und Positionen aus KI-Funktionen zählen im Leistungsbericht der Search Console unter dem Suchtyp "Web". Der Bericht "Generative AI performance" zeigt zusätzlich Klicks, Impressionen und CTR aus AI Overviews und AI Mode (Reiter Pages, Countries, Dates, Devices); Klicks und CTR kamen laut Blogbeitrag vom 01.12.2026 neu dazu. Im Insights-Bericht gibt es dazu Gruppen ähnlicher Suchanfragen mit Impression Share; Google schaltet das schrittweise frei, es kann also noch fehlen.
- Einbeziehung in KI-Funktionen: Die Einstellung "Search generative AI control" in der Search Console steuert, ob Links und Inhalte der Website in den KI-Funktionen erscheinen. Standard ist die Einbeziehung; seit dem 31.08.2026 gilt die Einstellung weltweit für alle Websites. Sie steuert nicht das KI-Training; dafür gibt es Google-Extended.
- Darstellung in der Suche steuern: `nosnippet`, `data-nosnippet`, `max-snippet`, `noindex`.
- KI-Agenten sehen eine Website über Screenshots, rohes HTML und den Accessibility-Tree. Laut web.dev hilft semantisches HTML (`<button>` und `<a>` statt umgebauter `<div>` und `<span>`, `for`-Attribut an `<label>`), und ein ständig springendes Layout verwirrt Agenten. Google nennt Protokolle wie das Universal Commerce Protocol als "emerging"; beobachten, nicht einbauen.

## Seitenerlebnis und Technik

- Core Web Vitals: LCP innerhalb von 2,5 Sekunden, INP unter 200 Millisekunden, CLS höchstens 0,1; als Messgröße gilt laut web.dev das 75. Perzentil der Seitenaufrufe, getrennt nach mobil und Desktop. Google empfiehlt gute Werte für den Erfolg in der Suche und für die Nutzererfahrung allgemein. Prüfen im Bericht Core Web Vitals der Search Console.
- Page Experience: Es gibt kein einzelnes Signal. Außer den Core Web Vitals helfen die anderen Aspekte dem Ranking nicht direkt; Google zeigt weiter die relevanteste Seite, auch bei schwachem Seitenerlebnis. Googles Fragen dazu: sichere Auslieferung über HTTPS, gute Darstellung auf Mobilgeräten, keine aufdringlichen Interstitials.
- URLs: lesbare Wörter statt langer ID-Nummern, Session-IDs vermeiden. Wörter mit Bindestrich trennen, nicht mit Unterstrich (Googles Empfehlung; Seite Stand 21.10.2026, Changelog-Eintrag 23.10.2026). Groß- und Kleinschreibung zählt: `/APPLE` und `/apple` sind für Google verschiedene URLs; wenn der Server beide gleich behandelt, einheitlich schreiben.
- Pro Inhalt eine URL: Google wählt die kanonische; Varianten daher bewusst zusammenführen (siehe "Vor dem Schreiben").
- CSS und JavaScript nicht vor Google sperren; sonst kann Google die Seiten unter Umständen nicht verstehen.
- Bilder mit kurzem, beschreibendem Alt-Text, der die Beziehung zwischen Bild und Inhalt erklärt.
- Unwichtig laut Google: das Keywords-Meta-Tag (Google nutzt es nicht), eine Wortzahl, eine ideale Zahl von Überschriften. Subdomain oder Unterverzeichnis: nach geschäftlichem Sinn entscheiden.
- Änderungen können nach wenigen Stunden wirken oder mehrere Monate brauchen. Vor einer Bewertung einige Wochen abwarten (Folgerung dieses Leitfadens).

Titel und Snippet:
- Jede Seite hat ein eigenes `<title>`: beschreibend und knapp, ohne Allerweltsbezeichnungen wie "Home", ohne wiederholte oder auf vielen Seiten gleiche Textbausteine.
- Markenname am Anfang oder Ende, abgesetzt durch ein Trennzeichen wie Bindestrich, Doppelpunkt oder senkrechten Strich. Veraltete Jahreszahlen im `<title>` vermeiden, wenn der sichtbare Titel aktualisiert wurde.
- Der Titeltext steht möglichst im ersten sichtbaren `<h1>`; es soll klar sein, welcher Text der Haupttitel der Seite ist.
- Die Meta-Description ist kurz, für die Seite einzigartig und nennt die wichtigsten Punkte. Gleiche oder ähnliche Beschreibungen auf jeder Seite helfen nicht. Google nutzt die Meta-Description nur manchmal und sonst Text von der Seite selbst.

Links:
- Jede wichtige Seite hat einen Link von mindestens einer anderen Seite der Website.
- Google kann Links in der Regel nur crawlen, wenn sie `<a>`-Elemente mit `href`-Attribut sind. Per JavaScript eingefügte Links sind crawlbar, wenn sie dieses Markup nutzen.
- Linktext beschreibend, nicht zu lang und für sich verständlich (Test: nur den Linktext lesen). Bei Bildlinks zählt der Alt-Text als Linktext.
- Für Links, die Google ohne Einschränkung verfolgen soll, ist kein `rel` nötig. Bezahlte Links erhalten `rel="sponsored"` (`nofollow` ist erlaubt, `sponsored` bevorzugt), Nutzerinhalte wie Kommentare und Forenbeiträge `ugc`, alles andere, was Google nicht verfolgen soll, `nofollow`.

## Strukturierte Daten

- Pflichtfelder müssen enthalten sein, damit Inhalte für eine Darstellung in der Suche infrage kommen; empfohlene Felder ergänzen Informationen. Jede Property-Liste auf der Quellseite zum jeweiligen Typ prüfen.
- Strukturierte Daten gehören zu dem, was bei KI-Inhalten von Hand geprüft werden muss (siehe "KI-Texte und KI-Bilder"). Für KI-Suche ist kein besonderes Markup nötig.
- Das FAQ-Rich-Result gibt es seit dem 7. Mai 2026 nicht mehr (Changelog 08.05.2026 und 15.06.2026). FAQ-Markup erzeugt dort keine Darstellung mehr.
- Bewertungen: Nicht auf der Seite und nicht im Markup gefälschte oder nicht offengelegte, durch einen Vorteil (Geld, Rabatte, Gutscheine, Gratisprodukte) veranlasste Bewertungen verwenden. Verstöße können zu einer manuellen Maßnahme führen.
- Produktdaten für Shops: siehe "Nur für Shops".

## Themen mit hoher Tragweite (YMYL)

- Google nennt Themen, die die Gesundheit, die finanzielle Stabilität oder die Sicherheit von Menschen oder das Wohl der Gesellschaft erheblich beeinflussen könnten, "Your Money or Your Life" (YMYL).
- Googles Systeme gewichten Inhalte mit starkem E-E-A-T (Experience, Expertise, Authoritativeness, Trust) bei solchen Themen noch stärker. E-E-A-T ist laut Google selbst kein einzelner Rankingfaktor; wichtigster Aspekt ist Trust (Vertrauen).
- Inhalte zu YMYL-Themen müssen laut Google "highly accurate and consistent with established expert consensus" sein.
- Die Richtlinien für Search Quality Rater nennen als Bereiche Health or Safety, Financial Security und Government, Civics & Society. Ihre Prüffrage: Würde ein vorsichtiger Mensch Experten oder hoch vertrauenswürdige Quellen aufsuchen, um Schaden zu vermeiden, und könnten selbst kleine Ungenauigkeiten schaden? Dann ist das Thema wahrscheinlich YMYL. Informationsseiten zu klaren YMYL-Themen müssen genau sein; dazu kann ein hohes Maß an Expertise nötig sein. Rater haben laut Google keinen Einfluss auf das Ranking, und ihre Daten gehen nicht direkt in die Algorithmen ein.
- Folgerung dieses Leitfadens: Bei YMYL-Themen sind Quellenangaben, erkennbare Fachkunde (Autor oder Prüfer) und der Abgleich mit dem Expertenkonsens kein Zusatz, sondern Teil der Seite. Dasselbe gilt für Aussagen in Alt-Texten, Meta-Descriptions und Markup.

## Nur für Shops

Dieser Abschnitt greift nur bei Websites, auf denen man Produkte kaufen kann. Für alle anderen Websites entfällt er.

Merchant listing und Product snippet:
- Nur Seiten, auf denen man ein Produkt kaufen kann, kommen für Merchant-listing-Darstellungen infrage, nicht Seiten mit Links zu anderen Anbietern. Für redaktionelle Produkttests und Vergleichsseiten kommt Product-snippet-Markup infrage. Die Merchant-listing-Seite unterstützt Seiten, die sich auf ein einzelnes Produkt (oder Varianten desselben Produkts) konzentrieren.
- Product, Pflicht: `name`, `image`, `offers` (als `Offer`; `AggregateOffer` reicht für Merchant listings nicht, weil der Händler der Verkäufer sein muss).
- Product, empfohlen: `description`, `brand.name`, `gtin` (oder die genaueste GTIN-Variante, nur als Zahl), `sku`, `mpn`, `category`, `aggregateRating`, `review`, `size`, `color`, `material`, `pattern`, `hasCertification`, `isVariantOf` oder `inProductGroupWithID` für Varianten.
- Offer, Pflicht: `price` (größer als 0) und `priceCurrency`, beides alternativ über `priceSpecification`.
- Offer, empfohlen: `availability`, `itemCondition`, `url`, `priceValidUntil`, `validFrom`, `validThrough`, `shippingDetails`, `hasMerchantReturnPolicy`.
- Angebotspreise: Zeitraum mit `validFrom` und `validThrough` oder mit `priceValidUntil` angeben (entweder `validThrough` oder `priceValidUntil`), jeweils Datum und Uhrzeit nach ISO 8601. Liegt `priceValidUntil` in der Vergangenheit, wird das Angebot unter Umständen nicht angezeigt.
- Versand: `OfferShippingDetails` am Offer, oder eine Standardregel für alle Produkte über `ShippingService` an der `Organization` (Eigenschaft `hasShippingService`). Für die Darstellung der Versanddetails sind `shippingDestination`, `shippingRate` (mit Währung wie das Angebot; Gratisversand mit Wert 0) und `deliveryTime` mit `handlingTime` und `transitTime` nötig.
- Rückgabe: `MerchantReturnPolicy` am Offer oder an der `Organization` (`hasMerchantReturnPolicy`). Pflicht: `applicableCountry` und `returnPolicyCategory`; bei `MerchantReturnFiniteReturnWindow` zusätzlich `merchantReturnDays`. Empfohlen: `returnFees`, `returnMethod`.
- Vorrang bei Widersprüchen, vom stärksten zum schwächsten (für Versand und Rückgabe gleich): Content API for Shopping; Einstellungen im Merchant Center oder in der Search Console; Markup am Produkt (Offer); Markup an der Organization. Laut Google genügt eine Seite mit der Versand- oder Rückgaberegel; sie muss nicht auf jeder Seite stehen.
- Die Listen geben den Stand der Quellseiten vom 03.11.2026 wieder. Vor dem Einbau die Quellseite zum Typ erneut lesen.

Merchant Center:
- KI-generierte Bilder müssen Metadaten enthalten, die mit dem IPTC-Wert `DigitalSourceType` = `TrainedAlgorithmicMedia` auf die KI-Erzeugung hinweisen; eingebettete Metadaten dürfen nicht entfernt werden.
- Mit generativer KI erstellte Titel und Beschreibungen gehören in die gesonderten Attribute `structured_title` und `structured_description`, jeweils mit `digital_source_type` = `trained_algorithmic_media`.
- Gesundheit und Arzneimittel: Produkteinträge sollen den geltenden Gesetzen und Branchenstandards folgen. Laut Richtlinie nicht erlaubt sind unter anderem nicht staatlich zugelassene Produkte, die so beworben werden, als seien sie sicher oder wirksam zur Vorbeugung, Heilung oder Behandlung einer bestimmten Krankheit, und Produkte, die als ebenso wirksam wie verschreibungspflichtige Arzneimittel dargestellt werden. Vor dem Einstellen die Richtlinie gegen das eigene Sortiment lesen.

## Recht

Dieser Leitfaden führt kein Branchenrecht. Das wird beim Einrichten des Projekts recherchiert und mit Quelle in `seo/hausregeln.md` festgehalten; nur was dort steht, gilt als hart. Ersetzt keine Rechtsberatung.

Aus den gelesenen Google-Seiten folgt dazu nur: Die Gesundheitsrichtlinie des Merchant Center erwartet, dass Produkteinträge den geltenden Gesetzen und Branchenstandards folgen (siehe "Nur für Shops"). Welches Recht im Einzelfall gilt, sagt diese Seite nicht.

## Spam-Richtlinien (Kurzliste)

Google erkennt Verstöße über automatische Systeme und bei Bedarf durch menschliche Prüfung, die zu einer manuellen Maßnahme führen kann. Die Richtlinien decken verbreitete Praktiken ab; Google kann gegen jede Art von Spam vorgehen, die es entdeckt.

- **Cloaking:** Nutzern und Suchmaschinen unterschiedliche Inhalte zeigen.
- **Doorway abuse:** Seiten oder Domains für ähnliche Suchanfragen, die Nutzer zu einer Zielseite leiten (Beispiel: mehrere Domains oder Seiten für Regionen oder Städte).
- **Expired domain abuse:** abgelaufene Domain kaufen und mit wertlosen Inhalten für Rankings umwidmen.
- **Hidden text or link abuse** und **Keyword stuffing**. Nicht dazu zählen Akkordeons, Tabs, Slider, Tooltips und Text nur für Screenreader.
- **Link spam:** Links hauptsächlich zur Manipulation des Rankings, etwa Linkkauf und Linkverkauf. Bezahlte Links sind nur erlaubt, wenn sie mit `rel="nofollow"` oder `rel="sponsored"` gekennzeichnet sind.
- **Machine-generated traffic:** automatische Abfragen an Google, auch das Abrufen von Ergebnissen zur Platzierungsprüfung ohne ausdrückliche Erlaubnis.
- **Malware** und **Back button hijacking** (Eingriff in die Browser-Navigation, sodass der Zurück-Knopf nicht zur vorigen Seite führt; eigene Richtlinie seit 13.04.2026).
- **Sneaky redirects**, **Misleading functionality**, **Scam and fraud**.
- **Scaled content abuse:** viele Seiten hauptsächlich zur Ranking-Manipulation, ohne Nutzen für Nutzer, egal wie erstellt. Beispiele: viele Seiten mit generativer KI ohne Mehrwert, Scraping, Zusammenstückeln fremder Inhalte, mehrere Websites, um den Umfang zu verbergen. Solche Inhalte auf der eigenen Website aus der Suche ausschließen.
- **Scraping** und **Thin affiliation** (Affiliate-Seiten mit unverändert kopierten Händlerbeschreibungen).
- **Site reputation policy:** Inhalte Dritter, die hauptsächlich wegen der bestehenden Rankingsignale der Gastgeber-Website veröffentlicht werden. Websites, die Nutzerinhalte vorsehen, etwa Foren und Kommentarbereiche, sind davon ausgenommen.
- **User-generated spam:** Spam von Nutzern in Kanälen für Nutzerinhalte (Foren, Kommentare, Dateiablagen, Konten auf Hosting-Diensten). Googles Tipps: neue Nutzer ohne Reputation per `noindex` vom Index fernhalten, `nofollow` oder `ugc` an Links in nicht vertrauenswürdigen Inhalten, Moderation, Missbrauchsregeln, Prüfung auf Spam-Muster. Seiten, die zum direkten Teilen gedacht sind und nicht zur Suche, standardmäßig mit `noindex` oder robots.txt aus der Suche halten; Anmeldungen, indexierte Seiten und Impressionen in der Search Console beobachten (Änderung vom 26.10.2026).

## Quellen

Alle Seiten am 03.11.2026 gelesen, sofern nicht anders vermerkt. "Stand" ist das Datum aus der Fußzeile der Seite; wo die Seite keines nennt, steht "gelesen".

- Core Updates: https://developers.google.com/search/docs/appearance/core-updates (Stand 01.12.2026, gelesen 20.12.2026; Text deckt sich mit diesem Leitfaden)
- Spam-Updates: https://developers.google.com/search/updates/spam-updates (Stand 01.12.2026, gelesen 20.12.2026; Text deckt sich mit diesem Leitfaden)
- Manuelle Maßnahmen, Hilfeseite: https://support.google.com/webmasters/answer/9044175 (gelesen 03.11.2026)
- Site-Reputation-Richtlinie im EWR, Blogbeitrag vom 28.08.2026: https://developers.google.com/search/blog/2026/08/update-site-reputation-policy (gelesen 03.11.2026)
- Hilfreiche, verlässliche, menschenzentrierte Inhalte: https://developers.google.com/search/docs/fundamentals/creating-helpful-content (Stand 05.10.2026)
- Generative KI-Inhalte: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content (Stand 01.12.2026, gelesen 20.12.2026; Text deckt sich mit diesem Leitfaden)
- KI-Funktionen in der Google-Suche, frühere Seite https://developers.google.com/search/docs/appearance/ai-features (gelesen 20.12.2026: laut Changelog-Eintrag vom 02.12.2026 entfernt, die Adresse leitet auf den Leitfaden zur Optimierung für generative KI um)
- Optimierung für generative KI-Suche: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (Stand 02.12.2026, gelesen 20.12.2026)
- Websites für KI-Agenten (web.dev): https://web.dev/articles/ai-agent-site-ux (gelesen 03.11.2026)
- Inhalte steuern: https://developers.google.com/search/docs/crawling-indexing/control-what-you-share (Stand 21.10.2026)
- Search Console, Search generative AI control: https://support.google.com/webmasters/answer/16908024 (gelesen 03.11.2026)
- Search Console, Bericht Generative AI performance: https://support.google.com/webmasters/answer/16984139 (gelesen 20.12.2026)
- Search-Console-Berichte zu generativer KI, Blogbeitrag vom 01.12.2026: https://developers.google.com/search/blog/2026/12/search-generative-ai-insights (gelesen 20.12.2026)
- Status-Dashboard, December 2026 core update: https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X (gelesen 20.12.2026)
- Status-Dashboard, January 2027 core update: https://status.search.google.com/incidents/fU879N8NogSGvAqh2dqp (gelesen 20.12.2026)
- Feedback zu Ranking-Änderungen: https://developers.google.com/search/docs/ranking/submit-feedback (Stand 03.12.2026, gelesen 20.12.2026)
- Über Ranking-Updates informiert bleiben: https://developers.google.com/search/docs/ranking/stay-informed (Stand 01.12.2026, gelesen 20.12.2026)
- Spam-Richtlinien: https://developers.google.com/search/docs/essentials/spam-policies (Stand 28.08.2026)
- Nutzer-Spam verhindern: https://developers.google.com/search/docs/monitor-debug/prevent-abuse (gelesen 03.11.2026)
- Seitenerlebnis: https://developers.google.com/search/docs/appearance/page-experience (Stand 22.09.2026)
- Core Web Vitals: https://developers.google.com/search/docs/appearance/core-web-vitals (Stand 10.12.2025)
- Core Web Vitals, Schwellen und Perzentil (web.dev): https://web.dev/articles/vitals (gelesen 03.11.2026)
- SEO-Starter-Guide: https://developers.google.com/search/docs/fundamentals/seo-starter-guide (Stand 01.12.2026, gelesen 20.12.2026; die Aussage zu doppelten Inhalten gilt weiter)
- URL-Struktur: https://developers.google.com/search/docs/crawling-indexing/url-structure (Stand 21.10.2026)
- Crawlbare Links: https://developers.google.com/search/docs/crawling-indexing/links-crawlable (Stand 10.12.2025)
- Links qualifizieren (sponsored, ugc, nofollow): https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links (Stand 10.12.2025)
- Titel-Links: https://developers.google.com/search/docs/appearance/title-link (Stand 10.12.2025)
- Snippets: https://developers.google.com/search/docs/appearance/snippet (Stand 20.04.2026)
- Bewertungs-Snippets: https://developers.google.com/search/docs/appearance/structured-data/review-snippet (Stand 08.09.2026)
- Merchant listing: https://developers.google.com/search/docs/appearance/structured-data/merchant-listing (Stand 08.09.2026)
- Versandrichtlinie: https://developers.google.com/search/docs/appearance/structured-data/shipping-policy (Stand 08.09.2026)
- Rückgaberichtlinie: https://developers.google.com/search/docs/appearance/structured-data/return-policy (Stand 08.09.2026)
- Merchant Center, KI-generierte Inhalte: https://support.google.com/merchants/answer/14743464 (gelesen 03.11.2026)
- Merchant Center, Gesundheit und Arzneimittel: https://support.google.com/merchants/answer/17234034 (gelesen 03.11.2026)
- Richtlinien für Search Quality Rater (PDF, Fassung vom 11.09.2025): https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf (Stand 11.09.2025)
- Changelog der Dokumentation: https://developers.google.com/search/updates (gelesen 20.12.2026)
- Status-Dashboard der Suche: https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history (gelesen 20.12.2026)
