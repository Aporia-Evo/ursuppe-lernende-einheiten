# Literaturabgleich: Wie neu sind die Befunde aus Stufe 2b? (20.10.2026)

Prüfstand: V = Volltext selbst durchsucht, A = nur Zusammenfassung oder Suchauszug gesehen, R = nur aus der Recherche des Nutzers oder einem Review.

## Z80-Arbeit (Cicala, Niklasson, Randazzo, Boukortt und andere, arXiv 2607.09211 v2, 02.09.2026), V
Volltext aus der HTML-Fassung von arXiv geladen (lokal z80_volltext.txt) und nach learn, plastic, Baldwin, lifetime, local search, phenotyp, hill, memetic durchsucht.
1. Es gibt kein Lernen einzelner Programme, keine lokale Suche und keinen Baldwin-Bezug. "learning" meint dort die Population: Niche-Austausch erzeugt einen "emergent learning curriculum", und Abschnitt 4.8 "Curriculum learning" wechselt die Aufgabe für alle Nischen der Reihe nach.
2. Es gibt aber eine Veränderung im Leben, die bleibt. Was ein Programm bei der Prüfung an seinen eigenen Bytes verändert, wird zurückgeschrieben und vererbt. Das ist Selbstveränderung durch den eigenen Code, keine Suche mit Bewertung. Zu unserem Lerner unterscheidet es sich doppelt: Unser Lerner sucht mit Bewertung, und seine Arbeitskopie wird nicht vererbt.
3. Eine abgestufte Bewertung nach dem arithmetischen Abstand der Ausgabe brachte dort keinen Unterschied zur binären Bewertung, weder mit noch ohne Nischen. Unser Befund, dass Bits-Selektion (Hamming) nicht hilft und sogar schadet, ist damit in der Richtung nicht neu. Die Verschlechterung durch das Hamming-Maß ist eine eigene Beobachtung in unserem Aufbau.
4. Dort gibt es eine Stoffwechselstrafe für Rechenschritte bei der Prüfung. Sie verändert, wie Lösungen umgesetzt werden (bedingtes HALT), nicht wie oft. Bei uns fehlt jede Kostenart, auch Lernkosten (modell_luecken.md, Punkt 4).
5. Prüfbudget dort: B = 512 Instruktionen. Unsere Lehre zur Schrittgrenze betrifft also eine Größe, die auch dort gesetzt werden muss. Ob sie dort Lösungen abschneidet, ist nicht geprüft.
6. Der Z80-Befehlssatz hat Addition, und die Läufe gingen über rund 1 Mio. Epochen. Dass bei uns 2x ohne Lernen in 65536 Epochen nie erreicht wurde, hängt deshalb vom Substrat (BFF kennt nur plus und minus 1) und von der Laufdauer ab.

## Weitere Arbeiten
Hinton und Nowlan 1987: Lernen macht ein nadelförmiges Ziel erreichbar. V laut Recherche, Grundidee bekannt.
Mayley 1996 (Evolutionary Computation 4(3)): Assimilation braucht Lernkosten und Nachbarschaftskorrelation. A.
Paenke, Sendhoff, Kawecki 2007; Ancel 2000; Mery und Kawecki 2004: Lernen kann Evolution beschleunigen oder bremsen. A und R.
Eine Arbeit "On Crossing Fitness Valleys with the Baldwin Effect" untersucht analytisch und in Simulation, wie der Baldwin-Effekt Täler überquert. A. Autoren und Jahr nicht geprüft. Mills und Watson (Southampton) arbeiten nachweislich zu Assimilation und Kanalisierung im Baldwin-Effekt (A), ob die Tal-Arbeit von ihnen ist, ist nicht geprüft.
Lenski, Ofria, Pennock, Adami 2003: Komplexe Funktionen entstehen über belohnte Teilfunktionen. A.
Neutralität in der genetischen Programmierung: neutrale Schritte gelten als sehr wichtig für den Fortschritt (z. B. Arbeit zu Phenotype Search Trajectory Networks, arXiv 2211.08516). A.
Knierim und andere 2026 (arXiv 2607.01483): Mutations-Zufallswege finden BFF-Replikatoren mindestens so leicht wie Paarinteraktionen. A. Umkehrende Replikatoren laut Review im Volltext beschrieben (R).
Agüera y Arcas und andere 2024 (arXiv 2406.19108): BFF-Replikatoren ohne Fitness, palindromischer Replikator. A und R.
Avida-Arbeiten zu Plastizität (Lalejini und andere 2021; Pontes und andere 2020): Plastizität bzw. Lernen entsteht dort durch Evolution, z. B. über Sensorbefehle. Ein vorgegebener Lerner mit lokaler Suche kommt dort nicht vor. A und R.

## Einordnung der eigenen Befunde
Bekannt, bei uns in einem neuen Substrat bestätigt: Talüberquerung durch Lernen, Verdecken ohne Assimilation bei kostenlosem Lernen, Bedarf an belohnten Bausteinen, Bedeutung neutraler Schritte, abgestufte Bewertung hilft nicht, wechselnde Kopierausrichtung.
Möglicherweise neu, schmal: (a) Nicht vererbtes Lernen mit lokaler Suche in einer BFF-Ursuppe mit Aufgabennischen. In der Z80-Arbeit und den gefundenen Avida-Arbeiten kommt das nicht vor. (b) Der Fall, in dem die wechselnde Kopierausrichtung die Lernbarkeit eines Programms ein- und ausschaltet, mit geprüftem Klammermechanismus (funktion_ERGEBNIS.md). Beides beruht auf einem Seed je Bedingung, (b) auf einem einzigen Programm.
Methodische Lehre ohne Neuheitsanspruch: Die Schrittgrenze kann gesuchte Lösungen abschneiden (grenze_ERGEBNIS.md).
Nicht geprüft: eine systematische Suche über Tierra, Avida und Stringmol mit Lernen, die Volltexte von Mayley, Paenke und der Tal-Arbeit, und Arbeiten nach September 2026. Ein Neuheitsnachweis ist das nicht.
