# abloesung_ERGEBNIS.md

Vorhersage: abloesung_VORHERSAGE.md, geschrieben am 21.10.2026 um 06:53 Uhr vor der Rechnung. Gerechnet am 21.10.2026, lokal, mit den Lernfunktionen aus soup2b_lern.py. Rohdaten: seeds\abloesung_proben.npz, seeds\abloesung_roh.npz. Tabelle je Seed: abloesung_tabelle.csv.

## Gruppen

F ist die '++'-Familie bei Epoche 1024, N sind alle anderen Bänder derselben Nische bei Epoche 2048. Gezogen wurden 512 Bänder je Seed, Nische und Gruppe nach der festen Regel. Verfügbar waren in F 1157 bis 13942 Bänder je Seed und Nische, in N 16321 bis 16384. Je Band gab es 4 Leben, also 2048 Leben je Zelle.

## Ergebnis (Spannweite über die Seeds 2 bis 5)

| Nische | Versuche | Bestehen F | Bestehen N | voll F | voll N |
|---|---|---|---|---|---|
| x | 0 | 0.00 bis 0.00 | 0.07 bis 0.24 | 0.00 bis 0.00 | 0.07 bis 0.23 |
| x | 256 | 0.32 bis 0.34 | 0.92 bis 0.93 | 0.32 bis 0.34 | 0.92 bis 0.93 |
| x | 512 | 0.62 bis 0.64 | 0.94 bis 0.96 | 0.61 bis 0.64 | 0.94 bis 0.96 |
| x | 1024 | 0.86 bis 0.89 | 0.97 bis 0.98 | 0.86 bis 0.89 | 0.97 bis 0.98 |
| x | 2560 | 0.98 bis 0.98 | 0.98 bis 0.99 | 0.98 bis 0.98 | 0.98 bis 0.99 |
| x+1 | 0 | 0.00 bis 0.00 | 0.75 bis 0.78 | 0.00 bis 0.00 | 0.00 bis 0.02 |
| x+1 | 256 | 0.32 bis 0.36 | 0.95 bis 0.97 | 0.24 bis 0.26 | 0.93 bis 0.95 |
| x+1 | 512 | 0.60 bis 0.66 | 0.96 bis 0.98 | 0.55 bis 0.60 | 0.96 bis 0.98 |
| x+1 | 1024 | 0.84 bis 0.88 | 0.98 bis 0.99 | 0.82 bis 0.87 | 0.97 bis 0.99 |
| x+1 | 2560 | 0.96 bis 0.97 | 0.99 bis 1.00 | 0.96 bis 0.97 | 0.99 bis 0.99 |

„Bestehen“ ist die mittlere exakte Wahrscheinlichkeit, die Teilprüfung mit drei verschiedenen Eingaben zu bestehen. „Voll“ ist der Anteil der Leben mit allen 16 Ausgaben richtig. Die erste echte Prüfung eines neugeborenen Bandes kommt nach 256 Versuchen.

## Abgleich

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| A1 | x + 1, 0 Versuche: N mindestens 0,3 über F in allen Seeds | 0,75 | erfüllt, N 0,75 bis 0,78, F 0,00 |
| A2 | x + 1, 256 Versuche: Unterschied unter 0,1 in mindestens 3 Seeds | 0,50 | nicht erfüllt, Unterschied 0.61 bis 0.63 in allen Seeds |
| A3 | x, 256 Versuche: beide Gruppen mindestens 0,9 | 0,60 | nicht erfüllt, F nur 0,32 bis 0,34 |
| A4 | x + 1, 256 Versuche: N mit mehr vollen Lösungen als F in allen Seeds | 0,60 | erfüllt, 0,93 bis 0,95 gegen 0,24 bis 0,26 |
| A5 | F voll in x + 1 nach 2560 Versuchen in mindestens 50 Prozent | 0,60 | erfüllt, 0,96 bis 0,97 |

## Lesart

Meine Erwartung (A2) war falsch, die Erwartung aus dem Review ist gestützt.

1. Das Erbgut der '++'-Familie besteht die Teilprüfung in keiner der beiden leichten Nischen. Mit Lernen braucht es mehrere Epochen. Nach 256 Versuchen besteht es mit etwa 0,33, nach 512 mit etwa 0,63, nach 1024 mit etwa 0,87, und erst nach 2560 Versuchen liegt es nahe bei den Nachfolgern.
2. Die Nachfolger bestehen bei der ersten echten Prüfung mit 0,92 bis 0,97. Bei einer Ausführungschance von 0,3 + 0,7 · p ergibt das in der ersten Lebensepoche etwa 0.98 gegen 0.54 in der x + 1-Nische und in der zweiten etwa 0.98 gegen 0.74.
3. Der Vorsprung hat in den beiden Nischen verschiedene Quellen:
   - In x + 1 liegt er schon im Erbgut. Die Nachfolger bestehen ohne Lernen mit 0,75 bis 0,78. Das passt zu Beinahe-Lösungen, für die 13/16 = 0,81 zu erwarten wäre. Ganz richtig ohne Lernen sind nur 0,2 bis 1,6 Prozent.
   - In x besteht das Erbgut der Nachfolger ohne Lernen nur mit 0,07 bis 0,24. Nach 256 Versuchen sind es aber 0,92 bis 0,93. Hier lernen die Nachfolger schneller, ihr Erbgut liegt näher an der Lösung.
4. Daraus folgt eine plausible Erklärung für die Ablösung: Die Nachfolger erreichen die Leistung früher im Leben, in x + 1 teils schon bei Geburt. Dafür braucht es keine Rechenstrafe für das Lernen.

Nicht gezeigt:

- Dass dieser Vorsprung die Ablösung in der Suppe tatsächlich verursacht. Gemessen ist nur die Prüfung, nicht der Fortpflanzungserfolg. Wie viel ein Vorsprung von etwa 0,4 in der ersten Lebensepoche wert ist, hängt von der Lebensdauer und den Kopiergelegenheiten ab. Beides ist in den leichten Nischen nicht gemessen.
- Warum sich die '++'-Familie anfangs gegen den Startkopierer durchsetzt. Naheliegend ist, dass sie schneller lernt als der Startkopierer. Geprüft ist das nicht.
- Die Gruppen stammen aus verschiedenen Zeitpunkten (1024 und 2048). Die Umgebung der Suppe war dabei verschieden, das spielt für diese Offline-Prüfung aber keine Rolle.

## Einordnung

Zusammen mit seeds_nachtrag_ERGEBNIS.md ergibt sich ein zusammenhängendes, aber nur teilweise geprüftes Bild:

1. Mit Lernen setzt sich früh eine Kopierer-Variante durch, die die leichten Aufgaben lernen kann.
2. Sie wird von Varianten abgelöst, die dieselbe Leistung früher im Leben erreichen. In x + 1 liegt diese Leistung schon fast im Erbgut. Das ist ein Schritt in Richtung genetischer Übernahme bei einer leichten Aufgabe.
3. Mit der Ablösung verschwindet nebenbei ein Baustein, der 2x leicht lernbar machte.

Zunehmende genetische Leistung bei einer leichten Aufgabe geht hier also mit abnehmender Lernbarkeit einer schweren Aufgabe einher. Ein Zusammenhang ist das, eine Ursache ist damit nicht gezeigt.
