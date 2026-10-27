# stufe3_weg21_ERGEBNIS.md

Geschrieben 27.10.2026 05:40. Vorhersage: stufe3_weg21_VORHERSAGE.md (27.10.2026 05:37). Lokal gerechnet in 16 Sekunden mit stufe3_weg21.py. Ergebnis in stufe3_weg21_lauf\stufe3_weg21_ergebnis.json.

## Kurzfassung

Vom eingesetzten Kandidaten k0 zu einem kopierfähigen genetischen 2x+1-Löser genügen 3 Befehlsänderungen, bei K0_s14 sind es 4. Für jedes Programm gibt es mehrere solche kleinsten Mengen. Sie bestehen fast immer aus einem `>`, einem `+` und einem weiteren `>` im Füll- oder hinteren Bereich. Für jede kleinste Menge gibt es eine Reihenfolge, bei der jeder Zwischenstand kopiert und die 2x+1-Bits nicht fallen. k0 selbst hat schon 112 von 128 Bits, weil 2x und 2x+1 sich nur im untersten Bit unterscheiden.

## Zahlen

Spalten: d ist die Zahl der Stellen mit anderer Befehlsklasse als k0. Dann folgen die Zahl der Teilmengen, die 2x+1 lösen, die kleinste Zahl von Änderungen für 2x+1 mit Kopie und die Zahl solcher kleinsten Mengen. Die letzten drei Spalten zählen kleinste Mengen, für die es eine Reihenfolge gibt, bei der jeder Zwischenstand kopiert, bei der zusätzlich die 2x+1-Bits nicht fallen, und bei der jeder Zwischenstand 2x löst.

| Programm | d | Teilmengen mit 2x+1 | kleinste Zahl | kleinste Mengen | mit Kopie | mit Kopie und Bits | mit 2x unterwegs |
|---|---|---|---|---|---|---|---|
| K0_s14 | 10 | 24 | 4 | 1 | 1/1 | 1/1 | 0/1 |
| K256_s11 | 13 | 528 | 3 | 8 | 8/8 | 8/8 | 0/8 |
| K256_s12 | 11 | 120 | 3 | 6 | 6/6 | 6/6 | 0/6 |
| K256_s13 | 12 | 157 | 3 | 5 | 5/5 | 5/5 | 2/5 |
| K256_s14 | 15 | 2112 | 3 | 8 | 8/8 | 8/8 | 0/8 |

Mit allen Klassenänderungen angewandt lösen alle 5 Programme auf k0 2x+1 und kopieren (selfrep1 64).

Kleinste Mengen (Stelle, neuer Befehl):
- K0_s14: 22 `>`, 29 `>`, 47 `+`, 51 `<`
- K256_s11: 24 `>`, 27 `+`, 39 `>`; 24 `>`, 27 `+`, 54 `>`; 24 `>`, 42 `+`, 54 `>`; 39 `>`, 42 `+`, 54 `>`; 24 `>`, 52 `+`, 54 `>`; 39 `>`, 52 `+`, 54 `>`; 24 `>`, 53 `+`, 54 `>`; 39 `>`, 53 `+`, 54 `>`
- K256_s12: 18 `>`, 26 `+`, 38 `>`; 18 `>`, 26 `+`, 48 `>`; 18 `>`, 26 `+`, 54 `>`; 18 `>`, 52 `+`, 54 `>`; 38 `>`, 52 `+`, 54 `>`; 48 `>`, 52 `+`, 54 `>`
- K256_s13: 17 `+`, 29 `[`, 45 `>`; 17 `+`, 29 `[`, 54 `>`; 45 `>`, 48 `+`, 54 `>`; 45 `>`, 52 `+`, 54 `>`; 45 `>`, 53 `+`, 54 `>`
- K256_s14: 25 `>`, 28 `+`, 38 `>`; 25 `>`, 28 `+`, 54 `>`; 25 `>`, 43 `+`, 54 `>`; 38 `>`, 43 `+`, 54 `>`; 25 `>`, 52 `+`, 54 `>`; 38 `>`, 52 `+`, 54 `>`; 25 `>`, 53 `+`, 54 `>`; 38 `>`, 53 `+`, 54 `>`

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| W0 | alle Klassenänderungen auf k0 ergeben 2x+1 mit Kopie | 0,80 | erfüllt, 5 von 5 |
| W1 | kleinste Zahl höchstens 4 bei allen 5 | 0,70 | erfüllt, 3, 3, 3, 3, 4 |
| W2 | Median der kleinsten Zahl höchstens 2 | 0,40 | verfehlt, 3 |
| W3 | bei allen 5 ein Weg mit Kopie in jedem Zwischenstand | 0,80 | erfüllt |
| W4 | bei mindestens 3 ein Weg mit Kopie und nicht fallenden Bits | 0,60 | erfüllt, 5 von 5, für alle kleinsten Mengen |
| W5 | bei mindestens 1 ein Weg mit 2x in jedem Zwischenstand | 0,40 | erfüllt, K256_s13 für 2 von 5 Mengen (mit `[` an Stelle 29) |

## Deutung, vorläufig

1. 2x+1 liegt vom eingesetzten 2x-Kopierer genauso weit entfernt wie 3x (stufe3_umbau: 3 Ersetzungen, ebenfalls kopiererhaltend, Bits monoton auf 4 von 6 Reihenfolgen). Trotzdem sind in stufe3_nische3 kopierfähige genetische 2x+1-Löser entstanden, kopierfähige 3x-Löser aber nicht.
2. Ein naheliegender Unterschied, nach Ansicht der Zahlen und nicht geprüft: Für 3x müssen drei bestimmte Stellen direkt am Baustein (12, 13, 14) bestimmte Werte bekommen. Für 2x+1 gibt es viele Möglichkeiten, die drei Befehle an verschiedenen Stellen im Füllbereich unterzubringen. Allein in diesen 5 Programmen finden sich 5 bis 8 kleinste Mengen je Programm. Das Ziel ist also für Mutationen viel größer. Prüfbar wäre das, indem man über alle 64 Stellen zählt, wie viele kleinste Mengen von k0 aus zu kopierfähigem 2x+1 und zu kopierfähigem 3x führen.
3. Die Reihenfolgen mit nicht fallenden 2x+1-Bits erklären auch, warum der Lerner in Nische 4 aus zugewanderten 2x-Kopierern leicht 2x+1-Phänotypen macht: Der Weg ist für Regel A mit Kopierschutz gangbar.

## Grenzen

Nur 5 Programme und nur Wege über deren eigene Klassenänderungen. Andere kleinste Mengen außerhalb dieser Stellen sind nicht gezählt. Die Bits sind die Bewertung des Lerners. In der Suppe wirkt die Dreierprüfung.
