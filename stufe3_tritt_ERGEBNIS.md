# stufe3_tritt_ERGEBNIS.md

Geschrieben 22.10.2026 14:22. Vorhersage: stufe3_tritt_VORHERSAGE.md. Gerechnet auf dem Hub, 16 Threads, 109 Sekunden. Rohdaten in ursuppe_2b\stufe3_tritt_lauf\tritt_out\tritt.npz.

## Ergebnis in drei Sätzen

Auf dem Weg zum verträglichen 2x-Programm gibt es keinen Trittstein in der Mitte. x taucht erst eine Änderung vor dem Ziel auf, alle Stufen davor lösen keine der geprüften Aufgaben. Die x-Löser der x-Nische liegen nicht näher am verträglichen 2x, sondern weiter weg, weil sie x über den Kopierapparat lösen und nicht über eine Zählschleife.

## Teil A: Zwischenstufen der 504 Wege

- 99.5 Prozent aller Zwischenstufen kopieren. Auf diesen Wegen geht die Kopierfähigkeit also fast nie verloren.
- x: Bei allen 504 Erbgütern löst eine kopierfähige Zwischenstufe x. Die erste solche Stufe liegt im Median 6 Änderungen nach dem Start und 1 Änderung vor dem Ziel. Verteilung der Startabstände: 0: 10, 4: 3, 5: 144, 6: 253, 7: 92, 8: 2. Die 10 Fälle mit Abstand 0 sind Erbgüter, die x schon beim Start lösen.
- x + 1: bei 4 Erbgütern.
- 2x schon vor dem gefundenen Ziel: bei 160 Erbgütern (32 Prozent), meist nach 6 von 7 Änderungen. Für sie ist d_sub um eins zu hoch geschätzt.
- 3x, 2x + 1, 4x: bei keinem Erbgut.

## Teil B: x-Löser der x-Nische

- In der x-Nische lösen 1323 Erbgüter x genetisch, 1296 davon kopieren.
- d_sub zum nächsten verträglichen 2x-Programm, 512 gezogene Erbgüter: 7 bei 213, 8 bei 299. Median 8.
- Häufigstes Gerüst: `{[.>{]},]{>.[{`. x entsteht hier, indem der Kopierkopf auf die Ausgabezelle gelenkt wird, nicht durch eine Zählschleife.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| A1 | bei mindestens der Hälfte eine kopierfähige x-Zwischenstufe | 0,60 | erfüllt, alle 504 |
| A2 | erste x-Stufe bei mindestens der Hälfte mindestens 4 Änderungen nach dem Start | 0,60 | erfüllt, Median 6. Die Lesart „mitten auf dem Weg“ trifft aber nicht zu, sie liegt am Ende. |
| A3 | 2x + 1, 3x oder 4x bei weniger als 5 Prozent | 0,75 | erfüllt, 0 |
| B0 | mindestens 512 kopierfähige x-Löser | 0,85 | erfüllt, 1296 |
| B1 | Median d_sub der x-Löser kleiner als 7 | 0,45 | verfehlt, 8 |
| B2 | mindestens 5 Prozent der x-Löser mit d_sub ≤ 2 | 0,30 | verfehlt, 0 |

## Deutung, vorläufig

1. Mit Aufgaben, die nur Eingabe und Ausgabe prüfen, lassen sich die ersten 5 bis 6 Schritte dieses Weges nicht belohnen. Die Zwischenstufen rechnen dasselbe wie der Start. Das passt dazu, dass die Bitzahl im Distanztest nie sank: Sie bleibt einfach gleich.
2. Die vorhandene x-Nische hilft nicht als Trittstein. Ihre Lösungen nutzen einen anderen Mechanismus, und der liegt weiter vom verträglichen 2x entfernt als das Erbgut der 2x-Nische.
3. Für Weg 2 heißt das: Innerhalb dieser Aufgabenfamilie gibt es keine geeigneten Zwischenaufgaben. Es bräuchte Aufgaben, deren Lösung schon einen Teil der Zählschleife verlangt. Die gibt es hier nicht, weil eine Schleife erst als Ganzes etwas Neues ausgibt.
4. Damit spricht einiges für Weg 1: den Aufbau so ändern, dass die Zählschleife kürzer wird oder Teile von ihr schon eine sichtbare Wirkung haben.

## Grenzen

Ein Seed, ein Checkpoint. Geprüft ist nur der Weg zum jeweils nächsten Ziel aus stufe3_distanz und nur sechs Aufgaben. Andere Ziele oder andere Aufgaben könnten Zwischenstufen sichtbar machen.
