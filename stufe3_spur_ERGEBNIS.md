# stufe3_spur_ERGEBNIS.md

Geschrieben 23.10.2026 01:09. Vorhersage: stufe3_spur_VORHERSAGE.md. Gerechnet auf dem Hub mit 16 Threads in 44 Minuten. Rohdaten in ursuppe_2b\stufe3_spur_lauf\spur_out\spur.npz.

## Ergebnis in drei Sätzen

Nach der vorher festgelegten Lesart ist der Zugang selten: Kein einziges der 2016 Leben kommt dem Ziel näher als 2 der etwa 7 nötigen Stellen, die meisten kommen nicht über 0 hinaus. Zugleich verändert der Lerner schon in den ersten 1024 Versuchen fast alle Stellen außerhalb des Weges, im Mittel 47. Er verlässt also die Umgebung des Startprogramms, lange bevor er auf dem Weg vorankommt.

## Zahlen

- Kontrolle: 0 Erfolge, Endbitwerte gleich wie in stufe3_suche Regel A.
- Höchster Fortschritt je Leben: 0: 1294, 1: 704, 2: 18. Median 0.
- Leben mit f ≥ d − 1: 0. Die Probe beim Erreichen von d − 1 kam deshalb nie zur Anwendung.
- Anstiege und Rückgänge von f je Leben: jeweils Median 0.
- Mittlerer Fortschritt in den Schnappschüssen alle 1024 Versuche: 0,00 bis 0,02.
- Drift, also Stellen außerhalb des Weges, die vom Start abweichen: im Mittel 46,6 nach 1024 Versuchen, 48,4 nach 15360. Am Ende im Median 49, höchstens 55.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| R0 | Kontrolle gleich | 0,95 | erfüllt |
| R1 | Median des höchsten Fortschritts höchstens 3 | 0,60 | erfüllt, 0 |
| R2 | weniger als 5 Prozent mit f ≥ d − 1 | 0,70 | erfüllt, 0 |
| R3 | Probe gelingt bei weniger als der Hälfte | 0,50 | nicht anwendbar, kein Leben erreichte d − 1 |
| R4 | Median der Rückgänge mindestens 1 | 0,70 | verfehlt, 0 |
| R5 | Median der Drift am Ende mindestens 20 | 0,60 | erfüllt, 49 |

## Deutung, vorläufig

1. Nach der festgelegten Lesart ist es seltener Zugang. Der Lerner betritt den Weg zum nächsten verträglichen Ziel fast nie.
2. Zusätzliche Beobachtung, nach Ansicht der Daten und damit post hoc: Die Drift ist so stark, dass der Lerner die Umgebung des Startprogramms praktisch sofort verlässt. Nach 1024 Versuchen weichen im Mittel 47 der etwa 57 Stellen außerhalb des Weges vom Start ab. Der Weg ist aber relativ zum Startprogramm bestimmt. Für das stark veränderte Programm ist vermutlich ein anderes verträgliches Ziel das nächste, denn verträgliche Bausteine funktionieren an vielen Stellen. Der Fortschritt zu einem festen Ziel unterschätzt deshalb möglicherweise, wie nahe der Lerner irgendeinem verträglichen Ziel kommt.
3. Damit sind die beiden Fragen aus dem Review nur teilweise beantwortet. Zum ursprünglichen Weg ist der Zugang selten, und das hängt eng mit dem frühen Abwandern durch neutrale Drift zusammen. Ob der Lerner anderen verträglichen Zielen nahekommt, ist nicht gemessen.

## Grenzen

Ein Seed, ein Checkpoint. Der Fortschritt ist nur zu dem einen nächsten Ziel aus stufe3_distanz gemessen. Eine Messung des Abstands zum jeweils nächsten verträglichen Ziel entlang der Spur wäre aussagekräftiger. Sie ist teurer, weil dafür an vielen Zeitpunkten die Zielsuche aus stufe3_distanz wiederholt werden muss.
