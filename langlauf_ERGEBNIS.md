# Ergebnis: Langlauf ohne Lernen bis Epoche 65536 (validierung_s1)

Vorhersage: langlauf_VORHERSAGE.md (18.10.2026, 21:27). Lauf fertig am 19.10.2026 gegen 1:17. Ab dem Abend liefen andere Rechnungen parallel, daher schwankt die Zeit je Epoche (0,09 bis 0,24 s). Auf das Ergebnis hat das keinen Einfluss.

## Verlauf
x gelöst ab Epoche 512, x + 1 ab 4864 (vorher Beinahe-Lösung, die nur bei x = 0 falsch liegt). Ende: x 97,1 % voll richtig, x + 1 93,1 %.
Nischen 2x, 3x + 1, 5x + 3, x², x² + x, 2x² + 1: in 65536 Epochen an keinem der 256 Logpunkte ein einziger bestandener Test (pass_frac überall 0).
Kopierer laut Detektor: 93,7 % bei 4096, 87,0 % am Ende, dazwischen 87 % bis 95 %.

## Vorhersagen
A1 (Stufe ab 2x gelöst, P 0,25): nicht eingetroffen.
A2 (Nische ab 2x einmal über 1 % bestanden, P 0,40): nicht eingetroffen, es gab keinen einzigen bestandenen Test.
A3 (Kopierer über 50 % am Ende, P 0,80): eingetroffen.
A4 (x + 1 am Ende mindestens 50 % voll richtig, P 0,70): eingetroffen.

## Einordnung
Nach dem eigenen Kriterium der Vorhersage ist die Landschaft oberhalb von x + 1 für diese Leiter und diesen Zeitraum flach. Der große Moment kam nicht. Die Analyse der Nachbarschaft (tal_ERGEBNIS.md) erklärt das: Von den entwickelten Lösungen liegt 2x mindestens vier Byte-Ersetzungen entfernt, und Zwischenstufen werden von der Selektion nicht belohnt.
