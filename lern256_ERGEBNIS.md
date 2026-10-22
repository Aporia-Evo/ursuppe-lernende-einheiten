# Ergebnis: Lernen über das Tal, L = 256 gegen L = 0 (drei Nischen x, x + 1, 2x)

Vorhersage: lern256_VORHERSAGE.md (19.10.2026, vor dem Start, Nachtrag Z1 und Z2 nach dem Lauf). Lauf B (L = 0) fertig gegen 1:50, Lauf A (L = 256) am 19.10.2026 gegen 7:09, je 8192 Epochen, Seed 1. A brauchte 1,2 bis 2,8 s je Epoche, B 0,2 s.
Abbildung: lern256_verlauf.png (in der 2x-Nische liegen die Erbgutkurve von A und die Kurve von B beide auf null).

## Gelöst (mindestens 10 % voll richtig an zwei Logpunkten)
x: A Arbeitskopie ab Epoche 0, A Erbgut ab 512; B ab 512.
x + 1: A Arbeitskopie ab 128, A Erbgut nie (höchstens 6,9 %); B ab 1408.
2x: nie, weder in A noch in B.

## 2x-Nische
A: Gelernte 2x-Lösungen in der Arbeitskopie über den ganzen Lauf, im Mittel 0,101 % der Bänder (rund 16 von 16384), höchstens 0,17 %. Erste Hälfte 0,093 %, zweite 0,108 %. Im Erbgut nie eine 2x-Lösung (Checkpoints 1024 bis 8192).
B: kein einziger bestandener Test.
Erbgut der 2x-Nische am Ende: In A geben 82 % x + 1 für x ab 1 aus (darin 5,7 % volle x + 1-Lösungen), 7 % x, 1 % konstant 0. In B sind es 46 % für x + 1 ab 1 (darin 43 % voll), 46 % x, 2 % konstant 0.

## Verdecken
A Ende, Arbeitskopie gegen Erbgut voll richtig: x 96,3 % gegen 8,7 %, x + 1 97,3 % gegen 5,9 %. Das Erbgut für x fiel von 93 % (Epoche 640) auf unter 10 %, weil das Lernen die Fehler ausgleicht und die Selektion sie nicht mehr sieht. Das ist der Verdeckungseffekt nach Mayley (1997), hier sehr ausgeprägt.

## Vorhersagen
H1 (2x in der Arbeitskopie gelöst, P 0,35): nicht eingetroffen, höchstens 0,17 %.
H2 (Erbgut mindestens 1 % 2x, P 0,20): nicht eingetroffen, 0.
H3 (B nie ein bestandener 2x-Test, P 0,95): eingetroffen.
H4 (A löst x und x + 1 früher als B, P 0,75): eingetroffen (Arbeitskopie 0 und 128 gegen 512 und 1408).
H5: entfällt, weil H1 nicht eintraf.
H6 (Kopierer über 50 % in beiden, P 0,80): eingetroffen, 96 % in beiden.
H7 (A mittlerer 2x-Bestehensanteil über 0,1 %, P 0,60): knapp eingetroffen, 0,101 %.
Z1 und Z2 (Lernbarkeit des Erbguts, post hoc): nicht entscheidbar. In je 4000 Offline-Leben mit 2560 Schritten aus A 1024, A 8192 und B 8192 gab es keinen einzigen Treffer.

## Einordnung
Mit Lernen überquert die Suppe das Tal zu 2x, aber nur in der Arbeitskopie und auf sehr niedrigem, gleichbleibendem Niveau. Ohne Lernen geschieht das in 8192 Epochen nie, und in 65536 Epochen auch nicht. Lernen hebt also die Decke der Arbeitskopie über x + 1 hinaus. Eine Assimilation ins Erbgut (Baldwin-Effekt im engeren Sinn) zeigt sich in 8192 Epochen nicht. Stattdessen verdeckt das Lernen die Fehler im Erbgut der unteren Stufen. Das passt zu Mayley (1997) und zu Paenke, Sendhoff und Kawecki (2007): Lernen kann die genetische Evolution beschleunigen oder bremsen, je nach Form der Landschaft.
Vermutung, nicht geprüft: Die wenigen 2x-Lerner der Suppe stammen aus ungewöhnlich langen Leben oder brauchen mehr als 512 Schritte. Offline mit 2560 Schritten und 512 Ausführungsschritten gelingt es aus diesem Erbgut nicht.
Einschränkung: ein Seed je Bedingung.
