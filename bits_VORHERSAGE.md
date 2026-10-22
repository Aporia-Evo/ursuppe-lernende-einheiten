# Vorhersage: abgestufte Selektion nach richtigen Bits (bits_s1)

Geschrieben: 18.10.2026, 23:25, vor dem Start. Der Trittstein-Lauf läuft noch, sein Zwischenstand war beim Schreiben bekannt (Verschiebe-Nische gelöst, aber ohne Schleife, 2x bei 0 Treffern).

## Anlass
Der Trittstein "x verschieben" erzwingt keine Schleife. Die Population löst ihn, indem sie eine Null aus dem leeren Nachbarbereich über die Eingabe kopiert. Ohne Schleife kann ein Programm nur x + c oder eine Konstante ausgeben, jede Aufgabe mit Steigung 1 ist also schleifenlos lösbar. Die Nachbarschaftsanalyse (trittstein_suche.md) zeigte für 2x aber ein örtliches Gefälle in richtigen Bits (89 auf bis zu 98 von 128). Hier wird geprüft, ob Selektion nach Bits die Suppe über das Tal zu 2x bringt.

## Methode
soup2b_v2.py, kein Lernen (L = 0), Leiter v1 (x, x+1, 2x, 3x+1, Stufen 4 bis 7 wie im Langlauf), Seed 1, 8 Nischen zu 128 x 128, 16384 Epochen, --select bits, sonst Standardwerte (p_succ 1,0, p_base 0,3, CNP 0,05). Erfolgswahrscheinlichkeit p = 0,3 + 0,7 * Bits/24 aus 3 zufälligen Eingaben je Epoche. Checkpoints alle 1024 Epochen, 4 Threads.
Vergleich: Langlauf validierung_s1 (gleicher Seed, gleiche Leiter, exakte Selektion), dort bis Epoche 33024 null Treffer in 2x.
Gelöst heißt wie bisher: full_frac mindestens 0,1 an zwei aufeinanderfolgenden Logpunkten.
Mittlere Bits je Nische berechne ich nachträglich aus den Checkpoints über alle 16 Eingaben (0 bis 128).

## Vorhersagen
B1: 2x wird bis Epoche 16384 gelöst. P = 0,25
B2: Die mittleren Bits der Bänder in der 2x-Nische liegen im letzten Checkpoint über 98 von 128. P = 0,45
B3: x und x+1 werden trotzdem gelöst (gelöst nach obigem Kriterium). P = 0,85
B4: Kopierer über 50 % am Ende (Detektor). P = 0,75
B5: Eine Stufe über 2x wird gelöst. P = 0,07
B6: Falls 2x gelöst wird, nutzt das häufigste 2x-Programm eine Schleife, die über die Eingabe zählt. P = 0,90

## Risiko
Bits belohnen auch Programme, die keine Kopierer sind, aber ähnliche Ausgaben machen. Ohne Kopieren verbreiten sie sich jedoch nicht, daher erwarte ich keinen Zusammenbruch.
