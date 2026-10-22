# Vorhersage: Kann der Lerner das Tal zu 2x in einem Leben überbrücken? (Offline-Test, post hoc zum Pilot)

Geschrieben: 19.10.2026 01:18, vor der Rechnung.

## Methode
Lernregel wie in soup2b_lern.py: Je Schritt wird ein zufälliges Byte (Position 0 bis 63, Wert 0 bis 255) der Arbeitskopie ersetzt. Die Änderung bleibt, wenn die richtigen Bits über alle 16 Eingaben nicht sinken. Ziel ist 2x.
Lebenslänge S = 40, 160, 640 und 2560 Schritte. Das entspricht etwa L = 4, 16, 64 und 256 bei rund 10 Epochen Lebensdauer (0,10 Geburten je Band und Epoche in ungelösten Nischen des Langlaufs).
Startprogramme: (a) die 5 häufigsten voll richtigen x + 1-Programme aus dem Langlauf, Checkpoint 20480, je 2000 Leben; (b) 2000 zufällige Bänder aus der 2x-Nische des Langlaufs, Checkpoint 65536, je 1 Leben; (c) Kontrolle [->+a<], 1 Ersetzung von 2x entfernt, 2000 Leben.
512 Schritte je Ausführung, wie in den Nachbarschaftsanalysen. Funde werden mit 4096 Schritten nachgeprüft.
Grobe Rechnung vorab: Eine bestimmte Ersetzung trifft ein Schritt mit Wahrscheinlichkeit 1/16384. Ein 4-Ersetzungen-Tal ist damit in einem Leben praktisch unerreichbar.

## Vorhersagen
L1: Aus (a) und (b) erreicht kein einziges Leben bis S = 2560 die volle 2x-Lösung. P = 0,90
L2: Kontrolle (c) erreicht 2x bei S = 2560 in 5 % bis 25 % der Leben (Erwartung etwa 1 - exp(-2560/16384), also rund 14 %, falls der Weg nicht über schlechtere Bits führt). P = 0,70
L3: Die besten erreichten Bits aus (a) liegen bei S = 2560 unter 110 von 128. P = 0,60
