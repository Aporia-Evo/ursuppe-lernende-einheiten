# Vorhersage: Abgleich der Prüfprogramme (kein Evolutionslauf)

Geschrieben: 19.10.2026 09:00, vor der Rechnung.

## Frage
Liefert dasselbe gespeicherte Programm unter denselben Bedingungen im Prüfprogramm der Suppe (soup2b_lern.py: evaluate, out_row, score_bits16, full_correct_arr) und in meiner Offline-Kopie (Kernel: evaluate, outs_all, bits16) dasselbe Ergebnis, bei 512 und bei 4096 Ausführungsschritten?

## Was verfügbar ist
Die in der Suppe gemeldeten 2x-Arbeitskopien sind nicht gespeichert, die Checkpoints enthalten nur das Erbgut. Geprüft werden deshalb:
P1, P2: die beiden offline gelernten 2x-Lösungen (lernbarkeit_ERGEBNIS.md) und ihr Start-Erbgut G1, G2.
Kontrollen: [->++<] (positiv für 2x), [->+<] und [->+a<] (negativ, geben x aus), der Start-Kopierer {[.>{]...]{>.[{ (negativ).
Stichproben: je 2000 Bänder aus der 2x- und der x + 1-Nische von Lauf A (Checkpoint 8192), 2000 zufällige Bänder aus allen 256 Werten, 2000 zufällige Bänder nur aus Befehlsbytes und Null (viele Schleifen).
Verglichen werden für jede Eingabe 0 bis 15 das ganze Band nach der Ausführung (128 Bytes), die Ausgabe in Zelle 1 und der Abbruchgrund. Abbruchgründe kommen aus einer instrumentierten Kopie, die nur zählt, wenn sie bandgleich mit dem Original ist: Schrittgrenze erreicht, Programmzähler läuft hinten hinaus, offene [ ohne passende ], offene ] ohne passende [.
Außerdem: Bits und voll richtig für 2x mit score_bits16 und full_correct_arr der Suppe gegen meine bits16 und outs_all.

## Vorhersagen
A1: Beide Prüfprogramme liefern für alle Bänder, Eingaben und beide Schrittzahlen identische Bänder nach der Ausführung. P = 0,90
A2: P1 und P2 sind auch im Prüfprogramm der Suppe volle 2x-Lösungen, bei 512 und 4096 Schritten. P = 0,90
A3: Bei mindestens 1 % der Bänder aus der 2x-Nische unterscheiden sich die Ausgaben zwischen 512 und 4096 Schritten. P = 0,40
A4: Die Kontrollen verhalten sich wie erwartet (nur [->++<] ist volle 2x-Lösung). P = 0,95

## Verzweigung (aus dem Review)
Abweichung bei gleichen Bedingungen: zuerst den Unterschied im Code klären. P = 0,10
Erfolg nur bei 4096: Offline-Test an die Suppe angleichen. P = 0,15
Übereinstimmung: als Nächstes Entstehungsrate und Haltedauer erfolgreicher Arbeitskopien untersuchen, dafür braucht es einen Mitschnitt. P = 0,75
