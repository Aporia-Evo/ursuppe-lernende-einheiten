# stufe3_abgleich_VORHERSAGE.md

Geschrieben 24.10.2026 07:57, vor der Rechnung. Anlass: Review vom 24.10. In spur2 waren es 85 Leben mit Annäherung, im 100-%-Arm des Bremsvergleichs 30, obwohl die Läufe identisch sind.

Vermutete Ursache: Beide Zahlen zählen „irgendwann erreicht“, aber an verschiedenen Zeitpunkten und mit verschiedener Bedingung.
- spur2: Schnappschüsse 1 bis 16 (alle 1024 Versuche), D(t) ≤ D(0) − 2 und D(t) < h_orig(t), ursprüngliche Konstruktion gültig.
- bremse: Schnappschüsse 1, 4, 8, 16 (nach 1024, 4096, 8192, 16384 Versuchen), nur D(t) ≤ D(0) − 2.

Methode: Aus spur2.npz die Zählung mit den vier Bedingungskombinationen wiederholen (16 oder 4 Schnappschüsse, mit oder ohne h_orig). Dazu prüfen, ob die Programme des 100-%-Arms an den Schnappschüssen 1, 4, 8, 16 mit spur2 übereinstimmen und ob D dort gleich ist.

Vorhersagen:
- A1: spur2 mit 4 Schnappschüssen und ohne h_orig-Bedingung ergibt genau 30 Leben (P 0,90).
- A2: Programme und D stimmen an den vier Schnappschüssen in allen 2016 Leben überein (P 0,95).
- A3: Die h_orig-Bedingung ändert bei 16 Schnappschüssen fast nichts, höchstens 5 Leben Unterschied (P 0,70). Der Unterschied kommt also von der Zahl der Zeitpunkte.
