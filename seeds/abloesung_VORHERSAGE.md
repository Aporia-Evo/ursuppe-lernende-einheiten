# abloesung_VORHERSAGE.md

Geschrieben: 21.10.2026, 06:53 Uhr (Europe/Berlin), vor der Rechnung. Anlass: seeds_nachtrag_ERGEBNIS.md Fassung 2 und das Review vom 21.10.2026. Post hoc im Verhältnis zu den Seed-Läufen.

## Frage

Haben die Nachfolger der '++'-Familie in den leichten Nischen einen Vorsprung, weil ihr Erbgut die Teilprüfung schon ohne Lernen oft besteht? Und bleibt dieser Vorsprung bestehen, wenn man berücksichtigt, dass jedes Band vor seiner ersten Prüfung 256 Lernversuche bekommt?

## Gruppen (feste Regel, keine Auswahl nach Eigenschaften)

- Seeds 2 bis 5, Lauf A, Nischen x (Stufe 0) und x + 1 (Stufe 1).
- F: Bänder der Nische bei Epoche 1024 mit dem Gerüst {[.>{]++]{>.[{.
- N: alle Bänder derselben Nische bei Epoche 2048 mit einem anderen Gerüst.
- Je Seed, Nische und Gruppe werden 512 Bänder zufällig gezogen, mit numpy default_rng(4711 + 100 · Seed + 10 · Stufe + Gruppe), Gruppe 0 für F und 1 für N.

## Verfahren

- Je Band 4 Leben, also 2048 Leben je Gruppe, Nische und Seed.
- Das Lernen wird wörtlich aus task_step_learn in soup2b_lern.py übernommen: 256 Versuche je Epoche, Zufall h3(Seed', Epoche · 7 + 6, Lebensindex) mit smix, Bits für die Aufgabe der Nische, behalten bei nicht weniger Bits, exakte Abkürzung wie im Lauf, Grenze 4096 Schritte. Die Funktionen kommen aus soup2b_lern.py selbst.
- Seed' = 31337 + 10 · Seed + Stufe. F und N mit gleichem Lebensindex bekommen dieselbe Zufallsfolge.
- Gemessen wird nach 0, 1, 2, 4 und 10 Epochen, also nach 0, 256, 512, 1024 und 2560 Versuchen:
  - k, die Zahl richtiger Ausgaben unter 16 Eingaben;
  - die exakte Bestehenswahrscheinlichkeit der Teilprüfung mit drei verschiedenen Eingaben, C(k, 3) / C(16, 3);
  - volle Lösung, also k = 16.
- Teilprüfung und volle Lösung werden getrennt ausgewertet.
- Die erste echte Prüfung eines neugeborenen Bandes findet nach 256 Versuchen statt. Der Wert bei 0 Versuchen zeigt, was das Erbgut allein könnte.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| A1 | x + 1-Nische, 0 Versuche: N hat in allen 4 Seeds eine um mindestens 0,3 höhere mittlere Bestehenswahrscheinlichkeit als F. | 0,75 |
| A2 | x + 1-Nische, 256 Versuche (erste echte Prüfung): Der Unterschied N minus F liegt in mindestens 3 von 4 Seeds unter 0,1. | 0,50 |
| A3 | x-Nische, 256 Versuche: Beide Gruppen haben in allen Seeds eine mittlere Bestehenswahrscheinlichkeit von mindestens 0,9. | 0,60 |
| A4 | x + 1-Nische, 256 Versuche: N hat in allen 4 Seeds einen höheren Anteil voller Lösungen als F. | 0,60 |
| A5 | F erreicht die volle x + 1-Lösung nach 2560 Versuchen in mindestens 50 Prozent der Leben (Seeds zusammen). | 0,60 |

## Lesart

- A2 erfüllt: Bei der ersten echten Prüfung ist der Vorsprung klein. Der Vorsprung bei Geburt erklärt die Ablösung dann höchstens zu einem kleinen Teil.
- A2 verfehlt, also Unterschied von mindestens 0,1 in 2 oder mehr Seeds: Ein Vorsprung bei der Prüfung bleibt trotz Lernen. Er ist dann ein ernsthafter Kandidat für die Ablösung.
- In beiden Fällen ist das nur eine Aussage über die Prüfung. Den Fortpflanzungserfolg in der Suppe misst sie nicht.
