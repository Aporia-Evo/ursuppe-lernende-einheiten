# Ergebnis: abgestufte Selektion nach richtigen Bits (bits_s1)

Vorhersage: bits_VORHERSAGE.md (18.10.2026, 23:25). Lauf fertig am 19.10.2026 gegen 1:55, 16384 Epochen, Seed 1, Leiter v1, --select bits.

## Verlauf
x gelöst ab Epoche 2816 (bei exakter Selektion im Langlauf: 512), am Ende 70 % voll richtig.
x + 1 nie gelöst: Am Ende bestehen 60 % den Test mit 3 Eingaben, aber nur 0,5 % sind auf allen 16 richtig (höchstens 1,3 %). Es herrscht die Beinahe-Lösung, die nur bei x = 0 falsch liegt. Sie hat 127 von 128 Bits und damit fast dieselbe Erfolgschance wie die volle Lösung.
2x und höher: kein bestandener Test.
Mittlere Bits in der 2x-Nische (alle 16 Eingaben, aus den Checkpoints): 95,3 bei 1024, danach fallend bis 89,7 bei 16384. Maximum fast immer 97, einmal 99. Anfangs geben 95 % der Bänder dort konstant 0 aus (96 Bits), am Ende 17 %.
Kopierer laut Detektor: 95 % bis 97 % ab Epoche 4096.

## Vorhersagen
B1 (2x gelöst, P 0,25): nicht eingetroffen.
B2 (mittlere Bits über 98, P 0,45): nicht eingetroffen.
B3 (x und x + 1 gelöst, P 0,85): nicht eingetroffen, x + 1 wird nicht gelöst.
B4 (Kopierer über 50 %, P 0,75): eingetroffen.
B5 (Stufe über 2x, P 0,07): nicht eingetroffen.
B6: entfällt.

## Einordnung
Das Hamming-Maß ist hier irreführend. Für 2x mit seinen wenigen gesetzten Bits ist die Konstante 0 besser bewertet als jedes x + 1-Programm, und kleine Restfehler wie bei x = 0 kosten fast nichts. Abgestufte Selektion nach Bits macht die Suppe also langsamer und ungenauer, ohne über das Tal zu helfen. Ein anderes abgestuftes Maß (etwa der arithmetische Abstand) wäre denkbar, ist aber nicht getestet.
