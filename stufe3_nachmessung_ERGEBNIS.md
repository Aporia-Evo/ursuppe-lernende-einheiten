# stufe3_nachmessung_ERGEBNIS.md

Korrekturhinweis: Fassung 2 auf Anregung eines externen Reviews. Zahlen und Vorhersagen sind unverändert. Ergänzt sind drei Dinge: die ausdrückliche Kennzeichnung als eingeschränktes Modell, ein Hinweis zur Auslese über die Dreierprüfung und das bisher fehlende Auswerteskript stufe3_nachmessung_auswertung.py. Das Skript gibt alle Zahlen dieses Berichts wieder, einschließlich 326 und 323. Fassung 1 bleibt als frühere Artefaktversion erhalten.

Geschrieben 22.10.2026 16:14. Vorhersage: stufe3_nachmessung_VORHERSAGE.md. Gerechnet auf dem Hub in 3 Sekunden, die Auswertung lokal. Rohdaten in ursuppe_2b\stufe3_nachmessung_lauf\nachmessung_out\nachmessung.npz. Die Kopierfähigkeit stammt aus tritt.npz.

## Ergebnis in drei Sätzen

Der Einwand des Reviews trifft zu. Die Zwischenstufen haben meist andere Ausgaben als der Start, und ihre Bitwerte steigen und fallen. Bei knapp zwei Dritteln der Erbgüter ist eine 2x-Lösung nach der Regel des Lerners mit Kopierschutz erreichbar, und es gibt ein Gefälle, das allerdings meist nur 1 Bit beträgt.

## Zahlen (504 Erbgüter)

- Zwischenstufen ohne Start und Ziel, deren 16 Ausgaben vom Start abweichen: im Mittel 78 Prozent, Median 88 Prozent.
- Verschiedene Ausgabevektoren unter den kopierfähigen Zuständen je Erbgut: Median 15. Häufigste Werte: 15: 144, 21: 124, 14: 100, 20: 54.
- Bitwert der Zwischenstufen gegenüber dem Start: höher 33 Prozent, gleich 23 Prozent, niedriger 44 Prozent. Bitwert des Starts im Median 96 von 128.
- Erreichbarkeit nach der Regel (einzelne Änderungen innerhalb des Weges, jede kopierfähig, Bitwert nie niedriger): 2x-Lösung erreichbar bei 326 von 504 (65 Prozent).
- Gefälle: Ein erreichbarer Zustand vor der Lösung hat einen höheren Bitwert als der Start bei 323 von 504 (64 Prozent). Der größte Gewinn je Erbgut beträgt im Median 1 Bit, das Maximum 57 Bit.
- Aktualisierte Distanz, frühere 2x-Lösungen eingeschlossen: 6: 144, 7: 208, 8: 150, 9: 2. Median 7.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| N1 | mehr als 20 Prozent der Zwischenstufen mit anderen Ausgaben | 0,50 | erfüllt, 78 Prozent |
| N2 | Lösung für mindestens die Hälfte erreichbar | 0,55 | erfüllt, 65 Prozent |
| N3 | Gefälle für mindestens die Hälfte | 0,50 | erfüllt, 64 Prozent |
| N4 | Median der aktualisierten Distanz bleibt 7 | 0,65 | erfüllt |
| N5 | Median verschiedener Ausgabevektoren mindestens 3 | 0,50 | erfüllt, 15 |

## Deutung, vorläufig

1. Meine Aussagen in stufe3_tritt Fassung 1 waren falsch, nicht nur ungeprüft. Die Zwischenstufen rechnen nicht dasselbe wie der Start, und ihre Bitwerte bleiben nicht gleich.
2. Weg 2 ist damit nicht widerlegt. Teilleistungen gibt es, sichtbar in den Bitwerten, nicht in vollständig gelösten Aufgaben. Bei knapp zwei Dritteln der Erbgüter führt ein Weg nach der Regel des Lerners zum verträglichen 2x.
3. Das Gefälle ist aber flach, meist 1 Bit. Und jeder Schritt verlangt einen bestimmten von 16384 Vorschlägen. Dass der geschützte Lerner in 4096 Versuchen nie ankam (stufe3_vertraeglich), passt dazu. Ein Teil der Erklärung könnte auch die neutrale Drift sein, die schon in stufe3_ursache2 den direkten Weg zu 3x verdarb. Beides ist hier nicht getrennt gemessen.
4. In der Suppe selbst zählt bisher nur das Bestehen von drei Eingaben, die Bitwerte gehen nicht in die Auslese ein. Teilleistungen werden dort also nur innerhalb eines Lebens belohnt und gehen mit der Arbeitskopie verloren.

## Modellgrenze

Erreichbarkeit und Gefälle sind in einem eingeschränkten Modell berechnet. Es zählen nur Änderungen innerhalb des Weges vom Erbgut zum jeweils nächsten verträglichen Ziel. Der echte Lerner schlägt Änderungen an allen 64 Stellen vor und kann diese Wege verlassen, durch neutrale oder bessere Änderungen anderswo. Die Zahlen sagen deshalb nichts darüber, wie oft der echte Lerner ankommt.

## Bitwerte und Auslese

Bitwerte wirken in der Suppe nicht direkt auf die Auslese, denn sie hängt nur am Bestehen der Dreierprüfung. Teilweise richtige Programme können diese Wahrscheinlichkeit aber schon erhöhen. Ist ein Programm auf k der 16 Eingaben vollständig richtig, besteht es die Prüfung mit drei verschiedenen zufälligen Eingaben mit der Wahrscheinlichkeit C(k,3)/C(16,3) = k(k−1)(k−2)/3360. Bei k = 13 sind das etwa 0,51, bei k = 8 etwa 0,10. Wie viele Eingaben die Zwischenstufen vollständig richtig haben, ist hier nicht ausgewertet. Das folgt im Suchtest.

## Grenzen

Ein Seed, ein Checkpoint. Betrachtet werden nur Änderungen innerhalb des Weges zum jeweils nächsten Ziel. Erreichbarkeit ist damit eine untere Schranke, und Gefälle außerhalb dieser Wege sind nicht erfasst. Der Kopiertest prüft nur vorwärts mit Schwelle 5.
