# stufe3_vor_ERGEBNIS.md

Geschrieben 21.10.2026 17:42. Vorhersage: stufe3_vor_VORHERSAGE.md Fassung 2 (mit Nachtrag zum Ortswechsel). Gerechnet lokal, 12 Threads, Ordner C:\Users\joach\Documents\ursuppe_2b\stufe3_vor.

## Ergebnis in einem Satz

Alle fünf Prüfungen bestehen. soup3.py ist ohne Zeitplan Byte für Byte gleich zu soup2b_lern.py, die neuen Aufgaben sind richtig umgesetzt, und der Aufgabenwechsel bewertet die Arbeitskopie neu, so dass wieder gelernt wird.

## Einzelne Prüfungen

| Prüfung | Vorhersage | P | Ergebnis |
|---|---|---|---|
| V1 Handlösungen | alle 8 bestehen, höchstens 300 Schritte | 0,95 | erfüllt, 16 von 16 und 128 Bits für alle 8, höchstens 254 Schritte |
| V2 Gleichheit, L = 0 | gleich | 0,93 | erfüllt, Checkpoint bei Epoche 64 gleich, 16 Protokollzeilen gleich |
| V3 Gleichheit, L = 256 | gleich | 0,90 | erfüllt, Checkpoint gleich, 16 Protokollzeilen gleich, auch Annahmen und volle Arbeitskopien |
| V4 Wechseltest | wie beschrieben | 0,90 | erfüllt |
| V5 Rauchtest fünf Nischen | kein Absturz, Plan richtig, Schritte > 0 | 0,90 | erfüllt |

V1, Programme und höchste Schrittzahl über x = 0 bis 15:

| Stufe | Aufgabe | Programm | Schritte |
|---|---|---|---|
| 0 | x | `><[->+<]` | 198 |
| 1 | x + 1 | `>+<[->+<]` | 198 |
| 2 | 2x | `><[->++<]` | 212 |
| 3 | 3x + 1 | `>+<[->+++<]` | 226 |
| 4 | 5x + 3 | `>+++<[->+++++<]` | 254 |
| 8 | 3x | `><[->+++<]` | 226 |
| 9 | 2x + 1 | `>+<[->++<]` | 212 |
| 10 | 4x + 1 | `>+<[->++++<]` | 240 |

V4, ein Band mit dem Erbgut `><[->++a<]`, also 2x mit einem freien Platz in der Schleife:

- Epoche 0, Aufgabe 2x: 128 Bits.
- Epoche 1, Aufgabe 3x, mit Neuberechnung: Die Bitzahl ist 84. Das ist genau der unabhängig berechnete Wert, die Maske stimmt ebenfalls. Mit L = 256 folgen 222 Annahmen, danach steht das Band bei 100 Bits. Erbgut, prev und Geburtenzähler sind unverändert, die andere Nische ist nicht berührt.
- Gegenprobe ohne Neuberechnung: Das Band bleibt bei 128 Bits, mit 0 Annahmen. Ohne die Neuberechnung würde ein Band nach dem Wechsel also nie wieder lernen.
- Beobachtung, kein Kriterium: 3x ist in dieser einen Epoche nicht voll gelernt worden.

V5: In den Epochen 0, 4, 8, 12 und 16 haben die Nischen 2, 3 und 4 die Stufen (2, 8, 9), (8, 9, 2), (9, 2, 8), (2, 8, 9) und (8, 9, 2), wie geplant.

## Nebenbefunde, keine Kriterien

- Laufzeit bei Epoche 64, 3 Nischen, L = 256: soup2b_lern.py 1,53 s, soup3.py 1,76 s je Epoche. Das ist ein einzelner Messpunkt. Falls die Zähler wirklich etwa 15 Prozent kosten, wäre das für die Hauptläufe spürbar. Messen würde ich das getrennt, mit Gleichheitstest.
- V5 mit fünf Nischen und L = 256: lokal etwa 3,0 s je Epoche in den ersten 16 Epochen, nach 7,1 s in Epoche 0 mit Kompilieren. Frühe Epochen sind nicht repräsentativ. In Stufe 2b wurden spätere Epochen teurer.
- Rechenanteile in V5: Prüfung und Lernen kosten je Nische und Epoche etwa 0,8 bis 1,6 Milliarden Interpreterschritte, die Wechselwirkungen 8 bis 31 Millionen. Lernen ist also etwa hundertfach teurer als die eigentliche Evolution. Das passt zur Schätzung im Entwurf.
- Der Hub war nicht erreichbar, daher lief alles lokal (Nachtrag in der Vorhersagedatei).

## Dateien

soup3.py, stufe3_tests.py (V1 und V4), stufe3_vor_lauf.py (V2, V3, V5 und Vergleich), stufe3_vor\vergleich.json, stufe3_vor\v1_v4_lokal.json und die Laufordner alt_L0, neu_L0, alt_L256, neu_L256, v5_rauch.

## Nächster Schritt

Vorhersagedatei für den Vorlauf (Entwurf Abschnitt 8, Punkt 5) mit der Auswahlregel für T, einschließlich des Ausgangs „zu wenig Signal“. Gerechnet wird erst nach dem OK des Nutzers.
