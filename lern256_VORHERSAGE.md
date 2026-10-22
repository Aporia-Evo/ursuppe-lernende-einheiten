# Vorhersage: Lernen über das Tal, L = 256 gegen L = 0 (drei Nischen x, x + 1, 2x)

Geschrieben: 19.10.2026 01:22, vor dem Start.

## Vorwissen
Langlauf L = 0 (65536 Epochen), Trittstein- und Bits-Lauf: nie ein bestandener 2x-Test. Talbreite mindestens 4 Ersetzungen (tal_ERGEBNIS.md). Offline lernen 2 von 10 000 Leben mit 2560 Schritten von x + 1-Programmen aus 2x (lernbarkeit_ERGEBNIS.md). Tempotest L = 256 mit drei Nischen über 64 Epochen (Ordner tempo_L256): 1,2 s je Epoche, in der 2x-Nische schon 1 bis 3 Bänder mit gelernter 2x-Lösung (full_pheno_frac bis 0,00018). Dieser Tempotest ist bekannt und gehört nicht zur Auswertung.

## Methode
soup2b_lern.py, 3 Nischen zu 128 x 128 (Stufen x, x + 1, 2x), Seed 1, 8192 Epochen, exakte Selektion (1,0 oder 0,3, Test mit 3 Eingaben), Lernregel Bits nicht schlechter, sonst Standardwerte. Log alle 128 Epochen, Checkpoint alle 1024.
Lauf A: --learn 256 (12 Threads). Lauf B: --learn 0, sonst gleich (3 Threads).
Gelöst heißt mindestens 10 % an zwei aufeinanderfolgenden Logpunkten, getrennt für Arbeitskopie (full_pheno_frac) und Erbgut (full_geno_frac).

## Vorhersagen
H1: In A ist 2x in der Arbeitskopie gelöst bis 8192. P = 0,35
H2: In A erreicht das Erbgut der 2x-Nische irgendwann mindestens 1 % volle 2x-Lösungen (Assimilation). P = 0,20
H3: In B gibt es in der 2x-Nische nie einen bestandenen Test. P = 0,95
H4: In A sind x und x + 1 beide früher gelöst als in B (Arbeitskopie gegen Erbgut). P = 0,75
H5: Falls H1 eintrifft, liegt der Erbgut-Anteil in der 2x-Nische am Ende unter der Hälfte des Arbeitskopie-Anteils (Verdecken nach Mayley). P = 0,65
H6: Kopierer am Ende in beiden Läufen über 50 %. P = 0,80
H7: In A bestehen in der 2x-Nische über den ganzen Lauf gemittelt mehr als 0,1 % der Bänder den Test. P = 0,60

## Nachtrag nach dem Lauf, vor einer Zusatzrechnung (19.10.2026 07:09, post hoc)
Zusatzfrage: Wird in Lauf A Erbgut mit besserer Lernbarkeit ausgelesen? Je 4000 zufällige Bänder der 2x-Nische aus den Checkpoints 1024 und 8192 (A) sowie 8192 (B) bekommen offline ein Leben mit 2560 Schritten nach der Lernregel (512 Schritte je Ausführung, wie in lernbarkeit_VORHERSAGE.md).
Z1: Die Trefferquote bei A 8192 ist mindestens doppelt so hoch wie bei A 1024. P = 0,30
Z2: Die Trefferquote bei A 8192 ist höher als bei B 8192. P = 0,70
