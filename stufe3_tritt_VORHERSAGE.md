# stufe3_tritt_VORHERSAGE.md

Geschrieben 22.10.2026 14:18, vor jeder Rechnung. Anlass: stufe3_distanz_ERGEBNIS.md und die Entscheidung des Nutzers für Weg 2 (Zwischenschritte belohnen). Diese Prüfung legt noch keine Aufgaben fest. Sie misst offline, welche Trittsteine es auf dem Weg gibt.

## Frage

Lösen kopierfähige Zwischenstufen auf dem Weg vom Erbgut zum verträglichen 2x-Programm einfache Aufgaben, die man belohnen könnte? Und liegen die genetischen x-Löser der x-Nische näher am verträglichen 2x als die Erbgüter der 2x-Nische?

## Aufgaben, die geprüft werden

x (Stufe 0), x + 1 (1), 2x (2), 3x (8), 2x + 1 (9), 4x (11). Die ungesehenen Aufgaben 3x + 1, 4x + 1 und 5x + 3 werden nicht berührt.

## Teil A: Zwischenstufen

Grundlage sind die 504 Erbgüter mit gültigem Ziel aus stufe3_distanz (Rohdaten distanz.npz). Ziel ist jeweils das dort gefundene nächste verträgliche Programm. Für jede Teilmenge der nötigen Änderungen wird geprüft:
- Kopiert die Zwischenstufe (Selbstkopietest vorwärts, Schwelle 5)?
- Welche der sechs Aufgaben löst sie mit 16 von 16 Eingaben?

Je Erbgut wird festgehalten, ob es eine kopierfähige Zwischenstufe gibt, die x löst, und wie viele Änderungen sie vom Start und vom Ziel entfernt ist. Dasselbe gilt für die anderen Aufgaben.

## Teil B: x-Löser als Ausgangspunkt

Gezogen werden 512 Erbgüter der x-Nische (Nische 0) von AF bei Epoche 768, mit Seed 12, aus denen, die x genetisch lösen und kopieren. Für sie wird d_sub zum nächsten verträglichen 2x-Programm berechnet, genau wie in stufe3_distanz.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| A1 | Bei mindestens der Hälfte der 504 Erbgüter gibt es eine kopierfähige Zwischenstufe, die x löst | 0,60 |
| A2 | Bei mindestens der Hälfte davon liegt die erste solche Zwischenstufe mindestens 4 Änderungen vom Start entfernt | 0,60 |
| A3 | Eine kopierfähige Zwischenstufe, die 2x + 1, 3x oder 4x löst, kommt bei weniger als 5 Prozent der Erbgüter vor | 0,75 |
| B0 | Es gibt mindestens 512 Erbgüter in der x-Nische, die x lösen und kopieren | 0,85 |
| B1 | Median von d_sub der x-Löser ist kleiner als 7, der Median der 2x-Nische | 0,45 |
| B2 | Mindestens 5 Prozent der x-Löser haben d_sub ≤ 2 | 0,30 |

## Lesart

- A1 und A2 erfüllt: x ist ein Trittstein, der mitten auf dem Weg liegt. Eine Belohnung von x mit Zählschleife könnte den Weg halbieren. Allerdings löst ein Kopierer x auch auf andere Weise. Ob x die richtige Struktur belohnt, zeigt erst Teil B.
- B1 oder B2 erfüllt: Die x-Nische enthält schon Erbgüter nahe am verträglichen 2x. Dann wäre die bestehende Nischenleiter x und 2x ein möglicher Trittsteinweg, wenn der Austausch zwischen den Nischen reicht.
- B1 und B2 verfehlt: Die x-Löser lösen x auf eine Weise, die nicht zu 2x führt. Dann bräuchte es eine Zwischenaufgabe, die nur eine Zählschleife löst.

## Ort und Aufwand

Hub, 16 Threads, geschätzt unter 10 Minuten.
