# seeds_ERGEBNIS.md

Vorhersage: seeds_VORHERSAGE.md, geschrieben am 20.10.2026 gegen 21:15 Uhr vor jeder Rechnung. Gerechnet vom 20.10.2026, 18:55 UTC, bis 21.10.2026, 03:43 UTC.
Rohdaten: lokal ursuppe_2b\seeds (B-Läufe, lb\*.npz), ursuppe_2b\seeds\hub (A-Läufe, Checkpoints, lb\*.npz). Zusammenfassung: seeds_treffer.csv.

## Ablauf

- A mit Seed 2 bis 5 auf dem Hub (jh.ide3.de), vier Läufe gleichzeitig mit je 4 Threads, 4096 Epochen, Parameter wie lern256_A_L256. B mit Seed 2 bis 5 lokal mit learn 0. Seed 1 aus lern256_A_L256 und lern256_B_L0.
- Lernbarkeit mit lernbar.py: die Funktion lifetimes2 aus lernzeit, Seed 777, 3 Leben je Band, 49152 Leben je Teilmessung, Schrittgrenze 4096. Die A-Teilmessungen der Seeds 2 bis 5 liefen auf dem Hub, alle anderen lokal.
- Vorfall vor dem Start: Der Hub hatte den Server nach etwa 10 bis 15 Minuten ohne Aktivität heruntergefahren. Kein Lauf war betroffen, weil noch keiner lief. Neustart über die Hub-Schnittstelle. Ab dann hielt ein Kernel den Server wach, der jede Minute eine Zeile ausgab. Kein Lauf brach ab, keiner wurde fortgesetzt.

## Kontrollen

- V0 (P 0,97): erfüllt. A1 1024, A1 4096, B1 1024 und B1 4096 ergeben exakt 29/102, 59/240, 15/57 und 15/59 Treffer (S = 2560 / 10240) wie in lernzeit.
- V0h (P 0,93): erfüllt. Der Hub reproduziert A1 4096 mit 59/240. Die Trefferfelder sind Leben für Leben identisch mit der lokalen Messung.

## Treffer je Seed bei S = 2560 (je 49152 Leben)

| Seed | A bei 1024 / 2048 / 3072 / 4096 | B bei 1024 / 2048 / 3072 / 4096 | A 4096 > B 4096 |
|---|---|---|---|
| 1 | 29 / 47 / 50 / 59 | 15 / 13 / 13 / 15 | ja |
| 2 | 174 / 20 / 28 / 17 | 23 / 23 / 19 / 26 | nein |
| 3 | 112 / 24 / 34 / 26 | 15 / 16 / 21 / 14 | ja |
| 4 | 185 / 29 / 29 / 26 | 16 / 13 / 12 / 15 | ja |
| 5 | 156 / 34 / 29 / 25 | 9 / 10 / 5 / 10 | ja |

## Treffer je Seed bei S = 10240

| Seed | A bei 1024 / 2048 / 3072 / 4096 | B bei 1024 / 2048 / 3072 / 4096 | A 4096 > B 4096 |
|---|---|---|---|
| 1 | 102 / 202 / 198 / 240 | 57 / 56 / 45 / 59 | ja |
| 2 | 503 / 81 / 96 / 86 | 74 / 103 / 80 / 89 | nein |
| 3 | 345 / 105 / 135 / 105 | 60 / 84 / 102 / 95 | ja |
| 4 | 559 / 126 / 138 / 119 | 92 / 77 / 77 / 81 | ja |
| 5 | 454 / 139 / 104 / 98 | 30 / 31 / 24 / 38 | ja |

## Klassenanteile der 2x-Nische in Prozent (Beinahe / x + 1 voll / x / Rest)

Epoche 1024:

| Seed | A | B |
|---|---|---|
| 1 | 52 / 2 / 37 / 10 | 40 / 1 / 50 / 9 |
| 2 | 4 / 0 / 0 / 95 | 40 / 2 / 51 / 7 |
| 3 | 6 / 0 / 34 / 60 | 22 / 1 / 62 / 16 |
| 4 | 0 / 0 / 0 / 100 | 37 / 1 / 52 / 9 |
| 5 | 0 / 0 / 0 / 100 | 36 / 2 / 49 / 13 |

Epoche 4096:

| Seed | A | B |
|---|---|---|
| 1 | 78 / 5 / 8 / 9 | 4 / 40 / 48 / 8 |
| 2 | 81 / 1 / 6 / 12 | 6 / 38 / 49 / 7 |
| 3 | 81 / 2 / 8 / 9 | 4 / 41 / 47 / 8 |
| 4 | 81 / 1 / 9 / 8 | 4 / 41 / 46 / 9 |
| 5 | 82 / 1 / 8 / 9 | 3 / 42 / 45 / 9 |

## Abgleich der Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| V1 | A 4096 > B 4096 in allen 5 Seeds (S = 2560) | 0,55 | nicht erfüllt, 4 von 5. Seed 2: 17 gegen 26 |
| V1b | dasselbe in mindestens 4 von 5 Seeds | 0,75 | erfüllt |
| V2 | gepoolt A 4096 / B 4096 mindestens 1,5 | 0,70 | erfüllt, 153 / 80 = 1,91, Jeffreys 1,46 bis 2,51 |
| V3 | Anteil Beinahe bei 4096 in A höher als in B, alle 5 Seeds | 0,65 | erfüllt, A 78 bis 82 Prozent, B 3 bis 6 Prozent |
| V4 | standardisiert gepoolt A 4096 / B 4096 unter 1,3 | 0,55 | erfüllt, 1,18 [0,72; 1,95] |
| V5 | A 4096 > A 1024 in mindestens 4 von 5 Seeds | 0,50 | nicht erfüllt, nur Seed 1. In den Seeds 2 bis 5 fällt A von 112 bis 185 auf 17 bis 26 |
| V6 | kein Seed und Checkpoint mit 2x im Erbgut bei mindestens 1 Prozent der Bänder | 0,90 | erfüllt, 0 Bänder in allen 40 Teilmessungen |

Gepoolt bei S = 10240: 648 / 362 = 1,79, Jeffreys 1,58 bis 2,04. Standardisiert 1,27 [0,99; 1,62].
Die Jeffreys-Intervalle behandeln die Leben als unabhängig und erfassen die Streuung zwischen den Seeds nicht. Sie sind deshalb zu eng.
Standardisierung: Gewichte aus allen 40 Teilmessungen (Beinahe 38,5 Prozent, x + 1 voll 15,1, x 29,0, Rest 17,4). Mit Gewichten nur aus A 4096 und B 4096: 1,07 [0,64; 1,82].

Raten je Klasse bei 4096, S = 2560, alle Seeds zusammen:

| Klasse | A | B |
|---|---|---|
| Beinahe | 126 / 198408 (6,4e-4) | 8 / 10530 (7,6e-4) |
| x + 1 voll | 2 / 5181 (3,9e-4) | 58 / 99570 (5,8e-4) |
| x | 7 / 19092 (3,7e-4) | 5 / 114855 (0,4e-4) |
| Rest | 18 / 23079 (7,8e-4) | 9 / 20805 (4,3e-4) |

## Entscheidung nach der vorab festgelegten Regel

V1 ist nicht erfüllt. Mit 4 von 5 Seeds gilt die Hauptaussage „Lernen verändert das Erbgut der 2x-Nische in Richtung höherer Lernbarkeit“ nur als Hinweis, nicht als gesichert (Vorzeichentest einseitig p = 0,19).

## Was die Daten zeigen

1. Das Lernen verändert die Zusammensetzung des Erbguts in der 2x-Nische, in allen 5 Seeds und in derselben Richtung. Bei Epoche 4096 sind in A etwa 80 Prozent Beinahe-Lösungen, in B 3 bis 6 Prozent. In B herrschen volle x + 1-Lösungen und x vor. Weil A und B bei gleichem Seed in derselben Suppe beginnen und sich nur durch das Lernen unterscheiden, geht dieser Unterschied auf das Lernen zurück.
2. Gemessen an der Lernbarkeit für 2x ist der Unterschied bei 4096 klein und nicht in jedem Seed vorhanden: gepoolt Faktor 1,9, je Seed 0,65 bis 3,9. Nach Klassen standardisiert bleibt Faktor 1,18 mit einem Intervall um 1. Innerhalb der Klassen lernt Erbgut aus A nicht besser als Erbgut aus B. Bei Beinahe sind es 6,4e-4 gegen 7,6e-4.
3. In 2x ist kein Erbgut übergegangen (V6).

## Unerwarteter Verlauf (post hoc, nicht vorhergesagt)

In den Seeds 2 bis 5 von A besteht die 2x-Nische bei Epoche 1024 zu 60 bis fast 100 Prozent aus Programmen der Klasse Rest. In den Seeds 4 und 5 sind es 16382 und 16381 von 16384 Bändern. Diese Programme lernen 2x sehr oft: 624 von 174747 Leben bei S = 2560, also 3,6e-3. Das ist etwa sechsmal so oft wie bei Beinahe-Erbgut bei 4096.

Im Lauf werden sie von Beinahe-Lösungen verdrängt, und die gemessene Lernbarkeit fällt bis 4096 auf ein Viertel bis ein Zehntel. Der Bestand gelernter 2x-Lösungen in der Suppe zeigt dasselbe. Er hat seinen Höchstwert bei 0,38 bis 0,48 Prozent zwischen Epoche 768 und 1536 und fällt bis 4096 auf 0,04 bis 0,06 Prozent. Seed 1 zeigt diese frühe Phase nicht, sein Höchstwert liegt bei 0,17 Prozent.

In B gibt es diese frühe Rest-Phase nicht. Bei 1024 hat B in allen Seeds 7 bis 16 Prozent Rest.

Mögliche Lesart, nicht geprüft: Früh setzt sich in der 2x-Nische eine leicht lernbare Programmfamilie durch, weil gelernte 2x-Lösungen die volle Erfolgschance bringen. Das wäre Auslese nach Lernbarkeit. Später wandern Beinahe-Lösungen ein, die in der x + 1-Nische durch das Verdecken erhalten bleiben, und verdrängen sie. Ob die frühe Familie ein einzelner Klon ist, ob sie dem Ausreißer P1 ähnelt und woher die Beinahe-Lösungen kommen, ist nicht untersucht. Das bräuchte eine Nachtragsauswertung mit eigener Vorhersage.

## Folgerung

- Gesichert in 5 von 5 Seeds: Lernen verschiebt, welche Programmklassen sich in der 2x-Nische halten.
- Nicht gesichert: dass das Erbgut dadurch am Ende leichter 2x lernt. Der Unterschied liegt bei 4096 vor allem an der Zusammensetzung, und innerhalb der Klassen ist kein Vorteil zu sehen.
- Die frühere Beobachtung aus Seed 1, dass die Lernbarkeit in A über die Zeit steigt, lässt sich nicht verallgemeinern. In 4 von 5 Seeds fällt sie.
- Offen und neu: In 4 von 5 Seeds gibt es früh eine Phase mit sehr leicht lernbarem Erbgut, die nicht stabil bleibt.
