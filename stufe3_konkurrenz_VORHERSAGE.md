# stufe3_konkurrenz_VORHERSAGE.md

Geschrieben am 28.10.2026 gegen 05:14 Uhr, vor jeder Rechnung dieser Auswertung. Anlass ist ein Review zu stufe3_beinahe. Die Frage lautet: Wer ersetzt die vollständigen, kopierfähigen 2x+1-Löser? Gerechnet wird erst nach Freigabe durch den Nutzer.

## Daten

Teil A nutzt nur vorhandene Daten, ohne neuen Suppenlauf: die Schnappschüsse von Nische 4 in stufe3_beinahe_lauf/arme/*.npz nach 256, 512, 768 und 1024 Epochen, für 12 Arme (B0, B256, V0 und V256, jeweils mit den Seeds 21, 22 und 23).

Die Schnappschüsse liegen ungünstig. Bei V256 liegt der Gipfel bei Epoche 144 bis 176, der erste Schnappschuss bei 256 liegt also schon im Abstieg. Einen Zustand vor dem Gipfel gibt es nicht. Bei V0 liegt 256 vor dem Gipfel (296 bis 312), 512 liegt nach dem Einbruch.

## Methode Teil A

Für jedes Genom jedes Schnappschusses berechne ich die Ausgabe für alle 16 Eingaben. Ich verwende run_io aus soup3.py mit STEPS 4096 und Stufe 9 (2x+1). Daraus folgt k, die Zahl richtiger Eingaben, und die Menge der falschen Eingaben. Je Schnappschuss berichte ich:
- die Verteilung von k (0 bis 16),
- den Anteil der Genome mit k = 15, die nur bei x = 0 falsch liegen („Nullfall“),
- die genetisch erwartete Bestehensquote, das ist der Mittelwert von C(k,3)/C(16,3). Sie wird mit der gemessenen Bestehensquote derselben Epoche aus der Messreihe verglichen. Die gemessene Quote stammt aus dem Aufgabenschritt am Anfang der Epoche, der Schnappschuss vom Ende. Kleine Abweichungen sind deshalb auch ohne Lernen möglich.
- die 10 häufigsten Genome mit Anzahl, k, falschen Eingaben, selfrep1 (SK 4242, Index 0, Schwelle ≥ 5) und Hamming-Abstand zu B und zu V,
- für die häufigsten Genome zusätzlich selfrep1 mit den Partnerseeds 1 bis 8, als Zahl der Seeds mit ≥ 5.

## Vorhersagen Teil A

| Nr | Vorhersage | P |
|---|---|---|
| K1 | V0, Schnappschuss 512: Der Nullfall stellt in 3 von 3 Seeds mindestens 50 % der Nische | 0,50 |
| K2 | Ohne Lernen (6 Arme), Schnappschuss 1024: Die genetisch erwartete Bestehensquote liegt in 6 von 6 Armen höchstens 0,03 neben der gemessenen | 0,70 |
| K3 | Mit Lernen (6 Arme), Schnappschuss 512: Die gemessene Bestehensquote liegt in 6 von 6 Armen um mindestens 0,3 über der genetisch erwarteten | 0,70 |
| K4 | Ohne Lernen, Schnappschuss 512: Von den 5 häufigsten Genomen kopiert die Mehrheit (selfrep1 ≥ 5) in mindestens 5 von 6 Armen | 0,60 |
| K5 | Schnappschuss 512: Der mittlere k-Wert ist mit Lernen kleiner als ohne Lernen, in 6 von 6 Paaren (B und V, je 3 Seeds) | 0,60 |
| K6 | Schnappschuss 512: Der Nullfall ist bei V0 häufiger als bei V256, in 3 von 3 Seeds | 0,60 |

Begründung: Ohne Lernen braucht eine hohe Bestehensquote genetisch fast richtige Programme. V unterscheidet sich von B nur an Stelle 14. Eine Mutation dort macht aus V wieder ein Programm, das nur bei x = 0 falsch liegt. Mit Lernen kann die Arbeitskopie fehlende Eingaben nachlernen. Dann reichen genetisch schlechtere Programme.

## Teil B (nur Vorschlag, nicht Teil dieser Freigabe)

Ein Neulauf der drei V0-Arme mit Schnappschüssen alle 16 Epochen, je etwa 6 Minuten. Er würde die Zeit vor, während und nach dem Gipfel abdecken. Zuerst müsste geprüft werden, ob der Neulauf die gespeicherte Messreihe genau wiederholt. Für V256 würde das etwa 5 Stunden je Arm dauern. Dafür schreibe ich eine eigene Vorhersage, falls Teil A es nahelegt.

## Grenzen

Teil A beschreibt Häufigkeiten zu vier Zeitpunkten. Er zeigt keine Abstammung und keine Ursache. Dass ein Typ häufig ist, heißt noch nicht, dass er den Löser verdrängt hat. Die Kopierfähigkeit wird nur in einem einzelnen Paar geprüft, nicht im tatsächlichen Partnerumfeld.
