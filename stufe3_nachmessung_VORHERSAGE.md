# stufe3_nachmessung_VORHERSAGE.md

Geschrieben 22.10.2026 16:13, vor jeder Rechnung. Anlass: Ein externer Review zu stufe3_tritt_ERGEBNIS.md (Commit d3defab) zeigt eine Messlücke. Geprüft war nur, ob Zwischenstufen eine von sechs Aufgaben vollständig lösen. Ausgaben und Bitwerte wurden nicht erfasst. Siehe die Korrektur in stufe3_tritt_ERGEBNIS.md Fassung 2.

## Daten

Die 504 Erbgüter und Ziele aus stufe3_distanz (distanz.npz), dieselben Teilmengen der nötigen Änderungen wie in stufe3_tritt. Die Kopierfähigkeit je Teilmenge wird aus tritt.npz übernommen (Selbstkopietest vorwärts, Schwelle 5).

## Neu erfasst je Zwischenstufe

- alle 16 Ausgaben für x = 0 bis 15;
- der Bitwert für 2x (0 bis 128).

## Auswertung

1. Ausgaben: Anteil der Zwischenstufen (ohne Start und Ziel), deren 16 Ausgaben vom Start abweichen. Dazu die Zahl verschiedener Ausgabevektoren je Erbgut unter den kopierfähigen Zwischenstufen.
2. Bitwerte: Anteil der Zwischenstufen mit höherem, gleichem und niedrigerem Bitwert als der Start.
3. Erreichbarkeit nach der Regel des Lerners mit Kopierschutz: Ein Zustand ist erreichbar, wenn er von einem erreichbaren Zustand durch eine einzelne Änderung entsteht, kopiert und keinen niedrigeren Bitwert hat. Betrachtet werden nur Änderungen innerhalb des Weges zum jeweiligen Ziel. Das ist also eine untere Schranke, denn der Lerner kann auch andere Bytes ändern.
   - Ist eine 2x-Lösung erreichbar?
   - Gibt es einen erreichbaren Zustand mit höherem Bitwert als der Start, der noch keine Lösung ist? Das wäre ein Gefälle, das den Lerner leiten kann.
4. Aktualisierte Distanz: kleinste Zahl von Änderungen bis zu einer kopierfähigen Teilmenge, die 2x löst. Damit zählen auch die früheren 2x-Lösungen, die in stufe3_tritt bei 160 Erbgütern auftraten.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| N1 | Mehr als 20 Prozent der Zwischenstufen haben andere Ausgaben als der Start | 0,50 |
| N2 | Für mindestens die Hälfte der Erbgüter ist eine 2x-Lösung nach der Regel erreichbar | 0,55 |
| N3 | Für mindestens die Hälfte der Erbgüter gibt es einen erreichbaren Zustand mit höherem Bitwert als der Start, der noch keine Lösung ist | 0,50 |
| N4 | Der Median der aktualisierten Distanz bleibt 7 | 0,65 |
| N5 | Median der Zahl verschiedener Ausgabevektoren je Erbgut mindestens 3 | 0,50 |

## Lesart

- N2 und N3 erfüllt: Weg 2 ist im Prinzip offen. Es gibt Wege mit Gefälle, und belohnbare Teilleistungen liegen in den Bitwerten, nicht in vollständig gelösten Aufgaben. Dann wäre zu klären, warum der Lerner sie in 4096 Versuchen nicht findet.
- N2 erfüllt, N3 verfehlt: Die Wege sind gangbar, aber flach. Dann ist die fehlende Führung der Engpass.
- N2 verfehlt: Innerhalb der untersuchten Wege ist das Ziel nach der Regel nicht erreichbar.

## Ort und Aufwand

Hub, unter 5 Minuten.
