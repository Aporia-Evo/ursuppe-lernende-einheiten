# scope_ml_ki.md

Stand: 21.10.2026. Frage des Nutzers: Taugt Stufe 2b als Grundlage für spätere ML- und KI-Modelle, und woran müssten wir noch forschen, damit die Nützlichkeit einen Sprung macht?

Kurzantwort: Als direkte Grundlage für ML-Modelle taugt das BFF-Modell nicht. Es ist eine Fallstudie mit geprüfter Methode, die einen bekannten Mechanismus in einem neuen Substrat sichtbar macht. Ein nützliches Ergebnis für ML würde erst entstehen, wenn drei Dinge zusammenkommen: Aufgabenfamilien mit gemeinsamen Bausteinen, ein Lernverfahren, das selbst mitevolviert, und ein Test auf ungesehene Aufgaben. Bestehen müsste dieser Test bei gleichem Rechenbudget.

## 1. Was wir haben

Gezeigt, mit vorab festgelegten Vorhersagen und Kontrollen:

1. Lernen im Leben verändert, welches Erbgut sich durchsetzt. Das zeigt sich in 5 von 5 Seeds, im direkten Vergleich mit Läufen ohne Lernen aus derselben Anfangssuppe (seeds_ERGEBNIS.md).
2. Bei der leichten Aufgabe x + 1 läuft der Baldwin-Ablauf in zwei Schritten ab. Erst gewinnt die schneller lernende Familie, dann die Familie, die die Aufgabe fast im Erbgut trägt. Den Antrieb liefert der Vorsprung in den ersten Lebensepochen, gemessen als 1,78-fache Nachkommenrate bei Alter 0 und gleiche Rate ab Alter 4. Eine Lernstrafe ist dafür nicht nötig. Belegt ist das in einem Mitschnitt, Seed 2, x + 1-Nische (mitschnitt2_ERGEBNIS.md, abloesung_ERGEBNIS.md).
3. Bei der schweren Aufgabe 2x findet keine Übernahme statt. Ein Baustein, der 2x leicht lernbar machte, gehört zu einer Zwischenfamilie und verschwindet mit ihr (seeds_nachtrag_ERGEBNIS.md).
4. Programme, die beide Vorteile verbinden, sind auf 64 Bytes konstruierbar. Gefunden wurden 8 verschiedene Programme (kombi_ERGEBNIS.md Fassung 2). Ob sie sich in der Suppe halten, prüft der laufende Einwanderungstest. Der Zwischenstand aus einem Paar je Kandidat: Sie erzeugen mehr gelernte 2x-Lösungen, einen Häufigkeitsvorteil haben sie dabei bisher nicht.
5. Methode und Werkzeug:
   - Kausale Vergleiche bei gleicher Anfangssuppe und gleichen Zufallszahlen.
   - Blinde Suche mit gleichem Budget als Kontrolle.
   - Prüfbudget des Prüfers als eigene Fehlerquelle.
   - Mitschnitt von Herkunft und Nachkommen.
   - Läufe, die auf zwei Rechnern Byte für Byte gleich herauskommen, lokal und auf dem Hub.

## 2. Einordnung in die Literatur (Quellen über Crossref geprüft)

- Hinton und Nowlan 1987 (Complex Systems): Lernen glättet die Landschaft, aber nur, wenn Teil-Genotypen mit spürbarer Wahrscheinlichkeit im Leben zur Lösung kommen. Diese Quelle hat keine DOI und ist über Crossref nicht prüfbar.
- Mayley 1996, Evolutionary Computation 4(3), 10.1162/evco.1996.4.3.213: Für eine Übernahme ins Erbgut braucht es Lernkosten und Nachbarschaftskorrelation. Zeitkosten des Lernens sind eine solche Kostenform, das passt zu unserem Befund bei x + 1.
- Lande 2009, Journal of Evolutionary Biology, 10.1111/j.1420-9101.2009.01754.x: Nach einem Umweltwechsel steigt die Plastizität zuerst und wird dann langsam genetisch ersetzt. Unser Ablauf zwischen F und N entspricht diesem Muster.
- Kashtan und Alon 2005, PNAS, 10.1073/pnas.0503610102, sowie Kashtan, Noor und Alon 2007, PNAS, 10.1073/pnas.0611630104: Ziele, die wechseln und dabei Teilprobleme teilen, erzeugen modulare Lösungen und beschleunigen die Evolution.
- Parter, Kashtan und Alon 2008, PLoS Computational Biology, 10.1371/journal.pcbi.1000206: Evolution lernt aus früheren Umwelten, auf neue zu verallgemeinern.
- Watson und Szathmáry 2016, Trends in Ecology and Evolution, 10.1016/j.tree.2015.11.009, sowie Kouvaris, Clune, Kounios, Brede und Watson 2017, PLoS Computational Biology, 10.1371/journal.pcbi.1005358: Verallgemeinerung entsteht aus wechselnden Umwelten zusammen mit einem Sparsamkeitsdruck, ähnlich einer Regularisierung.
- Clune, Mouret und Lipson 2013, Proceedings of the Royal Society B, 10.1098/rspb.2012.2863: Verbindungskosten führen zu Modularität.
- Lehman und Stanley 2011, Evolutionary Computation, 10.1162/evco_a_00025: Novelty Search erhält Trittsteine.
- Lalejini und Ofria 2016, ALife, 10.7551/978-0-262-33936-0-ch063: Entstehung von Plastizität bei digitalen Organismen in Avida.
- Fernando, Sygnowski, Osindero, Wang und Schaul 2018, GECCO Companion, 10.1145/3205651.3205763: Meta-Lernen über den Baldwin-Effekt. Evolviert werden Startwerte, aus denen über eine Aufgabenverteilung schnell gelernt wird.
- Dohare und andere 2024, Nature, 10.1038/s41586-024-07711-7: Tiefe Netze verlieren beim fortgesetzten Lernen ihre Lernfähigkeit. Unser Befund ist nur eine Analogie dazu und nicht dasselbe: Die Übernahme einer leichten Aufgabe kostet die Lernbarkeit einer schweren.

Neuheit: Den Baldwin-Effekt als Rechenmodell gibt es seit 1987. Neu wäre allenfalls etwas Schmaleres. Erstens das Substrat, also nicht vererbtes Lernen im Leben in einer BFF-Suppe mit selbst ausgeführtem Kopieren und Aufgaben-Nischen. Zweitens der gemessene Nebeneffekt, dass die genetische Übernahme einer leichten Aufgabe die Lernbarkeit einer schweren beseitigt. Zwei Websuchen am 21.10.2026 fanden dazu keine Vorläufer. Das ist kein Nachweis.

## 3. Taugt es als Grundlage für ML und KI?

Direkt nicht:

- BFF-Programme mit 64 Bytes und einem Befehlssatz ohne Arithmetik sind weit von Modellen entfernt, die praktisch nützen.
- Der Lerner ist eine einfache lokale Suche, die wir von außen eingebaut haben.
- Die Aufgaben sind Spielaufgaben.

Übertragbar ist dreierlei:

1. Eine Einsicht, die man in ML prüfen könnte. Bei Meta-Lernen über eine Aufgabenverteilung (im Sinne von Fernando und anderen 2018) wäre zu erwarten, dass die Auslese schnelles Lernen bei häufigen, früh belohnten Aufgaben bevorzugt. Fähigkeiten für seltene, spät belohnte Aufgaben gingen dann verloren, auch wenn sie mit den häufigen vereinbar wären. Daraus folgen Vorhersagen über Aufgabenmischung, Belohnungszeitpunkt und Lernbudget je Aufgabe. Ob sie für neuronale Lerner gelten, ist offen.
2. Die Methode, für Systeme wie FunSearch oder AlphaEvolve mit Generator, Prüfer und Bibliothek:
   - Das Budget des Prüfers testen.
   - Immer eine blinde Suche mit gleichem Budget als Kontrolle mitlaufen lassen.
   - Kausale Vergleiche aus gleichem Startzustand führen.
   - Herkunft protokollieren.
   - Vorhersagen vorab festlegen.
3. Das Werkzeug: eine schnelle, geprüfte Testumgebung für Fragen zu Offenheit und Evolvierbarkeit.

## 4. Was für einen Sprung in der Nützlichkeit fehlt

Nach erwartetem Nutzen geordnet:

1. Aufgabenfamilien mit gemeinsamem Baustein und wechselnden Zielen. Etwa 2x, 3x, 2x + 1 und a + b, alle mit derselben Schleife lösbar, und die Aufgabe einer Nische wechselt periodisch (nach Kashtan und Alon; Parter und andere). Gemessen wird, ob der Baustein ins Erbgut übergeht und ob die Lernfähigkeit erhalten bleibt. Das ist der Kern von „generalisierbar“.
2. Ein Test auf ungesehene Aufgaben derselben Familie, zum Beispiel 4x + 1. Die Frage ist, ob Linien, die mit Lernen und wechselnden Zielen entstanden sind, solche Aufgaben bei gleichem Rechenbudget schneller lösen als Kontrollen. Das ist das Kriterium für Nützlichkeit. Ohne diesen Test bleibt alles Beschreibung.
3. Ein Lerner, der selbst evolviert. Die Vorschlagsverteilung oder Lernregel wird vererbt und mutiert, statt fest vorgegeben zu sein. Das ist die Brücke zu Meta-Lernen und lernenden Optimierern, und es entspricht der ursprünglichen Idee einer Einheit, die sich selbst aufbaut.
4. Ein Sparsamkeitsdruck, etwa Kosten je Ausführungsschritt wie im Z80-Paper. Nach Kouvaris und anderen gehört er zu den Zutaten für Verallgemeinerung.
5. Ein reicheres Substrat: Einfügen und Löschen bei der Mutation (Lücke 1 in modell_luecken.md), Arithmetik und längere Bänder.
6. Zwischenstufen erhalten, durch weniger Austausch zwischen Nischen oder einen Bereich, der Vielfalt belohnt (Quality-Diversity).
7. Übertragung auf einen neuronalen Lerner. Dieselbe Versuchsanordnung mit kleinen Netzen oder einem winzigen Transformer: Das Erbgut sind die Startgewichte, das Lernen im Leben ist Lernen im Kontext oder einige Gradientenschritte. Zeigt sich dort derselbe Verlust an Lernbarkeit, ist der Befund vom Substrat unabhängig, und daraus werden praktische Hinweise für Meta-Lernen und Lehrpläne.

## 5. Einschätzung (subjektiv, nicht gerechnet)

| Schritt | Chance auf ein klar deutbares Ergebnis | Chance auf etwas über bekannte Theorie hinaus |
|---|---|---|
| 1 und 2, im BFF-Modell | etwa 0,5 | etwa 0,15 |
| zusätzlich 3, ein evolvierender Lerner | etwa 0,4 | etwa 0,2 |
| 7, Übertragung auf neuronale Lerner | etwa 0,35 | etwa 0,25, mit dem größten Nutzen für ML |

Der Aufwand steigt in dieser Reihenfolge stark. Schritt 7 braucht vermutlich eine GPU.

Empfohlene Reihenfolge: zuerst Schritte 1 und 2 als nächste Hauptstufe. Ein positiver Test auf ungesehene Aufgaben wäre die Voraussetzung, dass sich Schritt 7 lohnt.
