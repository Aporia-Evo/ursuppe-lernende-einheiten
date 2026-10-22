# numba-Nachbau 2b: Validierung, Vorhersage (festgelegt 18.10.2026, 21:23 Uhr, Europe/Berlin)

Zweck: Prüfen, ob der CPU-Nachbau soup2b.py (numba, 12 Kerne) das Verhalten des cubff-Patches im Pilot zeigt, bevor lange Läufe darauf gestützt werden. Zählt nicht als Ergebnis.

Verfahren: soup2b.py, gleiche Semantik wie stufe2b_cubff.patch Fassung 4 bei L = 0 (BFF-Interpreter wie cubff, Test mit 3 Eingaben, Initiator 1,0 oder 0,3, 8 Nischen zu 128 x 128, cnp 0,05, Mutationsrate 1/4096, 8192 Schritte je Interaktion, Testgrenze 4096, Kopierer-Start). Zufallszahlen anders als cubff, deshalb nur statistischer Vergleich. Seed 1, 4096 Epochen, Log alle 256, Detektor alle 4096 auf 256 Bändern je Nische.

Vergleich: Pilot L = 0 mit cubff: x gelöst ab Epoche 576, x + 1 ab 1728, nichts darüber, Kopierer am Ende 92 %.

Vorhersagen:
- N1: x ist bis Epoche 2048 gelöst (mindestens 10 % voll richtig an zwei Logpunkten). P = 0,80
- N2: x + 1 ist bis Epoche 4096 gelöst. P = 0,60
- N3: keine Stufe ab 2x hat am Ende mehr als 0,1 % bestanden. P = 0,90
- N4: Kopierer am Ende im Mittel über 50 %. P = 0,80
- N5: eine Epoche dauert unter 0,3 s. P = 0,60

Bei klarer Abweichung (N1 oder N4 verfehlt) wird der Nachbau nicht für lange Läufe verwendet, bis die Ursache geklärt ist.
