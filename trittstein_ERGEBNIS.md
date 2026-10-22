# Ergebnis: Trittstein-Leiter (trittstein_s1)

Vorhersage: trittstein_VORHERSAGE.md (18.10.2026, 22:48, vor dem Start). Lauf fertig am 18.10.2026 gegen 23:37, 16384 Epochen, Seed 1, Leiter v2.
Einheitstest vor dem Start: Eine kleine Suppe mit je zwei Lösungen und zwei Fehlprogrammen pro Stufe wird auf allen 8 Stufen richtig bewertet. In der Verschiebe-Nische fällt das kopierende }. durch.

## Gelöst (mindestens 10 % voll richtig an zwei Logpunkten)
x: Epoche 512. x + 1: 2304. x verschieben: 1024 (Plateau bei 36 %, ab 4864 bei 95 %). 2x, 2x + 1, 3x + 1, x², x² + x: nie, kein einziger bestandener Test (pass_frac max 0).
Ende: x 96 %, x + 1 93 %, verschieben 95 % voll richtig. Kopierer laut Detektor 94 % bis 95 % ab Epoche 4096.

## Vorhersagen
T1 (verschieben gelöst, P 0,60): eingetroffen.
T2 (2x gelöst, P 0,30): nicht eingetroffen.
T3 (2x nach verschieben, P 0,80): entfällt, weil 2x nicht gelöst wurde.
T4 (Stufe über 2x, P 0,15): nicht eingetroffen.
T5 (Kopierer über 50 %, P 0,80): eingetroffen.

## Warum der Trittstein nicht trägt (Analyse nach dem Lauf, post hoc)
Die Population löst "x verschieben" ohne Schleife. Die häufigsten Programme kopieren x mit . in die Ausgabe und kopieren danach mit . eine Null aus Zelle 2 oder 3 auf die Eingabe. In einer Stichprobe von 800 Bändern aus dem letzten Checkpoint sind 760 voll richtig, keines davon macht einen Schleifenrücksprung. Bei Epoche 8192 sind die sechs häufigsten Programme ebenfalls schleifenlos. Keine Ein-Byte-Mutante dieser Programme kommt auf mehr als 2 von 16 Treffern bei 2x, 2x + 1 oder 3x + 1.
Mein Fehler bei der Vorbereitung: Ich habe nur }. gegen [->+<] geprüft, die kopierte Null habe ich übersehen.
Allgemeine Folgerung: Ohne Schleife kann ein Programm in die Ausgabe nur x + c oder eine Konstante schreiben, dazu stückweise Varianten durch das Überspringen bei x = 0. Jede Aufgabe mit Steigung 1 ist daher schleifenlos lösbar. Erst eine andere Steigung erzwingt eine Schleife, und damit ist die einfachste schleifenerzwingende Aufgabe schon 2x selbst oder ihr ähnlich. Eine Zwischenstufe im Sinne von "erst die Schleife, dann die Arithmetik" lässt sich über die Ausgabe allein nicht belohnen.

## Nächster Schritt
Abgestufte Selektion nach richtigen Bits (bits_VORHERSAGE.md), gestartet am 18.10.2026 gegen 23:27.
