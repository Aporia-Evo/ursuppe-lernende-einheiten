# Langlauf ohne Lernen: Vorhersage (festgelegt 18.10.2026, 21:27 Uhr, Europe/Berlin)

Frage: Ist die Decke bei x + 1 eine Frage der Zeit, oder bleibt die Landschaft oberhalb flach? Mit anderen Worten: Gibt es irgendwann einen großen Moment wie den Übergang in BFF?

Verfahren: soup2b.py (numba-Nachbau, 12 Kerne), Parameter wie im Pilot bei L = 0 (8 Nischen zu 128 x 128, Leiter x, x + 1, 2x, 3x + 1, 5x + 3, x², x² + x, 2x² + 1, cnp 0,05, Test mit 3 Eingaben, 1,0 oder 0,3, Testgrenze 4096, Kopierer-Start, Seed 1). Fortsetzung des Validierungslaufs ab dessen Checkpoint bei Epoche 4096 bis Epoche 65536. Log alle 256 Epochen, Detektor alle 4096 auf 256 Bändern je Nische, Checkpoint alle 4096.

Vorwissen: Der Validierungslauf war bis Epoche 1280 sichtbar (x zu 97 % gelöst, x + 1 zu 9 %), der Pilot mit cubff ist bekannt. Die Vorhersagen sind mit diesem Wissen gestellt.

Vorhersagen:
- A1: Irgendeine Stufe ab 2x wird bis Epoche 65536 gelöst (mindestens 10 % voll richtig an zwei Logpunkten). P = 0,25
- A2: Irgendeine Nische ab 2x erreicht bis 65536 überhaupt einmal mehr als 1 % bestanden. P = 0,40
- A3: Der Anteil der Kopierer bleibt am Ende im Mittel über 50 %. P = 0,80
- A4: In der Nische x + 1 sind am Ende mindestens 50 % voll richtig. P = 0,70

Gelöst ab 2x wäre der gesuchte große Moment. Bleibt alles unter 1 % bestanden, gilt die Landschaft für diese Leiter in diesem Zeitraum als flach.
