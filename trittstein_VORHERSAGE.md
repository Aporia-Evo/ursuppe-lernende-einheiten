# Trittstein-Leiter: Vorhersage (festgelegt 18.10.2026, 22:48 Uhr, Europe/Berlin)

Frage: Überquert die Suppe das Tal zwischen x + 1 und 2x, wenn eine Nische einen Trittstein belohnt, der Schleifen erzwingt?

Vorarbeit (post hoc zum Pilot, offengelegt): Von den 20 häufigsten vollständigen x + 1-Lösungen im Langlauf (Checkpoint Epoche 20480) erreicht keine einzige Ein-Byte-Mutante mehr als 2 von 16 Eingaben bei 2x, 2x + 1 oder 3x + 1. Mit einer Mutation erreichbar sind nur Ziele mit Steigung 1 (x + 2, max(x, 1)). Die Aufgabe "x verschieben" (Ausgabe x und Eingabebyte danach 0) löst [->+<] auf 16 von 16, das kopierende }. nur auf 1 von 16. Von [->+<] ist 2x ([->++<]) eine Mutation entfernt.

Verfahren: soup2b_v2.py, identisch mit soup2b.py bei Leiter v1 (geprüft vor dem Lauf, siehe unten). Leiter v2, eine Stufe je Nische: x, x + 1, x verschieben, 2x, 2x + 1, 3x + 1, x², x² + x. Sonst wie im Pilot bei L = 0: 8 Nischen zu 128 x 128, cnp 0,05, Test mit 3 Eingaben, 1,0 oder 0,3, Testgrenze 4096, Kopierer-Start. Seed 1, 16384 Epochen, 7 Kerne, Log alle 256, Detektor alle 4096. Gelöst heißt mindestens 10 % voll richtig (16 von 16) an zwei Logpunkten.

Vorhersagen:
- T1: Die Nische "x verschieben" ist bis 16384 gelöst. P = 0,60
- T2: Die Nische 2x ist bis 16384 gelöst. P = 0,30
- T3: Falls 2x gelöst wird, dann nach der Nische "x verschieben". P = 0,80
- T4: Eine Stufe über 2x (2x + 1 oder höher) ist bis 16384 gelöst. P = 0,15
- T5: Kopierer am Ende im Mittel über 50 %. P = 0,80

Prüfung vor dem Lauf: soup2b_v2.py mit Leiter v1 muss auf einer kleinen Suppe dasselbe Log und dieselbe Suppe liefern wie soup2b.py.
