# Ergebnis: Entwickelt sich bessere Lernbarkeit? (Offline, 4096 Schritte)

Vorhersage: lernzeit_VORHERSAGE.md, vor der Rechnung geschrieben, mit Nachtrag Z3 und Z4 vor der Zusatzrechnung. Gerechnet am 19.10.2026, 48 Minuten. Rohdaten: lernzeit_roh.npz (lokal), Raten je Klasse: lernzeit_raten.csv.
Einheit der Aussage: ein Populationslauf je Bedingung (Seed 1). Alle Unterschiede gelten nur für diese beiden Läufe.

## Raten je Bedingung (je 49152 Leben)
A 1024: Treffer 29 (5.90e-04) bei S = 2560, 102 (2.08e-03) bei S = 10240. Anteile: Beinahe 52%, x + 1 voll 2%, x 37%, Rest 10%.
A 4096: Treffer 59 (1.20e-03) bei S = 2560, 240 (4.88e-03) bei S = 10240. Anteile: Beinahe 78%, x + 1 voll 5%, x 8%, Rest 9%.
A 8192: Treffer 52 (1.06e-03) bei S = 2560, 173 (3.52e-03) bei S = 10240. Anteile: Beinahe 76%, x + 1 voll 6%, x 7%, Rest 11%.
B 1024: Treffer 15 (3.05e-04) bei S = 2560, 57 (1.16e-03) bei S = 10240. Anteile: Beinahe 40%, x + 1 voll 1%, x 50%, Rest 9%.
B 4096: Treffer 15 (3.05e-04) bei S = 2560, 59 (1.20e-03) bei S = 10240. Anteile: Beinahe 4%, x + 1 voll 40%, x 48%, Rest 8%.
B 8192: Treffer 18 (3.66e-04) bei S = 2560, 53 (1.08e-03) bei S = 10240. Anteile: Beinahe 4%, x + 1 voll 43%, x 46%, Rest 8%.
Klassen nach Ausgaben unter 4096 Schritten. Beinahe heißt x + 1 für x = 1 bis 15 und falsch bei x = 0. Fast alle Beinahe-Programme geben bei x = 0 eine 0 aus, das ist für 2x richtig.

## Vergleiche (Verhältnis der Raten, 95 %-Bootstrap-Intervall über Bänder)
L1 A 8192 gegen A 1024: 1.79 [1.16; 2.95], Treffer 52 gegen 29. Bei S = 10240: 1.70 [1.34; 2.16], Treffer 173 gegen 102.
L2 dasselbe innerhalb x + 1 ab 1: 1.25 [0.76; 2.22], Treffer 42 gegen 22. Bei S = 10240: 1.26 [0.98; 1.67], Treffer 152 gegen 79.
L3 A 8192 gegen B 8192: 2.89 [1.74; 5.60], Treffer 52 gegen 18. Bei S = 10240: 3.26 [2.48; 4.50], Treffer 173 gegen 53.
L4 dasselbe innerhalb x + 1 ab 1: 1.83 [1.05; 4.08], Treffer 42 gegen 13. Bei S = 10240: 2.10 [1.52; 2.99], Treffer 152 gegen 41.
Zusätzlich A 4096 gegen A 1024: 2.03 [1.33; 3.32], Treffer 59 gegen 29; innerhalb x + 1 ab 1: 1.50 [0.95; 2.59], Treffer 51 gegen 22. B 8192 gegen B 1024: 1.20 [0.61; 2.50], Treffer 18 gegen 15.

## Vorhersagen (Kriterium: Verhältnis mindestens 1,5 und Intervall ohne 1, Hauptkennzahl S = 2560)
L0 (A 8192 wiederholt 52 Treffer, P 0,97): eingetroffen.
L1 (A 8192 höher als A 1024, P 0,35): eingetroffen, 1,79.
L2 (innerhalb x + 1 ab 1, P 0,25): nicht eingetroffen, 1,25 mit Intervall über 1.
L3 (A 8192 höher als B 8192, P 0,70): eingetroffen, 2,89.
L4 (innerhalb x + 1 ab 1, P 0,30): knapp eingetroffen, 1,83, untere Intervallgrenze 1,05.
L5 (stetiger Anstieg in A, P 0,35): nicht eingetroffen, A 4096 (59) liegt über A 8192 (52).

## Zusatzrechnung (post hoc, Nachtrag Z3 und Z4)
Die Klasse x + 1 ab 1 besteht in A zu über 90 % aus Beinahe-Lösungen, in B ab Epoche 4096 zu über 90 % aus vollen x + 1-Lösungen.
Z4: Beinahe-Erbgut lernt 2x etwa doppelt so oft wie volles x + 1-Erbgut (A 8192 und B 8192 zusammen, S = 2560: 2,16 [1,24; 4,82], Raten 1,1e-3 gegen 5,1e-4). Eingetroffen (P 0,60).
Z3: Innerhalb der Beinahe-Lösungen ist zwischen A 8192 und B 8192 kein Unterschied nach dem Kriterium zu sehen (2,07 [0,59; sehr groß]). Eingetroffen (P 0,65). Die Trennschärfe ist hier gering, B hat nur 616 Beinahe-Bänder mit einem Treffer.

## Nachauswertung nach Review (post hoc, Nachtrag in lernzeit_VORHERSAGE.md vor der Rechnung)
Verhältnis der Veränderungen (A 8192 / A 1024) / (B 8192 / B 1024): bei S = 2560 1,49 [0,62; 3,82], bei S = 10240 1,82 [1,18; 2,84]. Der Vergleich war nicht vorab festgelegt.
Standardisiert auf die gemeinsame Klassenverteilung aller 6 Bedingungen (Beinahe 42 %, x + 1 voll 16 %, x 33 %, Rest 9 %):
  A 8192 / A 1024: 1,45 [0,88; 2,47] bei S = 2560, 1,57 [1,20; 2,07] bei S = 10240.
  A 8192 / B 8192: 1,75 [0,70; 6,64] bei S = 2560, 1,94 [1,11; 4,52] bei S = 10240.
  Verhältnis der Veränderungen, standardisiert: 1,02 [0,30; 4,72] bei S = 2560, 1,22 [0,62; 2,99] bei S = 10240.
Kleine Gruppen: x + 1 voll hat in A 1024 nur 259 Bänder (0 Treffer) und in B 1024 nur 117 (0 Treffer). Beinahe hat in B 4096 und B 8192 nur 667 und 617 Bänder (2 und 1 Treffer bei S = 2560). Der gesicherte standardisierte Anstieg in A bei S = 10240 hängt vor allem an den 0 Treffern der kleinen Gruppe x + 1 voll in A 1024. Innerhalb der großen Klasse Beinahe ist A 8192 / A 1024 bei S = 10240 nur 1,22 [0,93; 1,64].
D1 (Intervall schließt 1 ein bei S = 2560, P 0,70): eingetroffen. S1 (standardisiert unter 1,3, P 0,60): nicht eingetroffen, 1,45. S2 (standardisiert A 8192 / B 8192 mindestens 1,5 mit Intervall ohne 1, P 0,30): nicht eingetroffen bei S = 2560.
Nebenbefund: A 4096 liegt in fast allen Klassen über A 8192, auch innerhalb der Beinahe-Lösungen.

## Neuberechnung mit Jeffreys-Verteilung (Fassung 3, nach Review, post hoc)
Der Bootstrap über Bänder hält Klassen mit 0 Treffern in jeder Wiederholung bei 0 und unterschätzt so die Unsicherheit. Die Intervalle der Standardisierung oben sind deshalb zu eng. Neu: Rate je Bedingung und Klasse aus Beta(k + 0,5; n - k + 0,5), 20000 Ziehungen, gleiche Gewichte. Die 3 Leben eines Bandes gelten dabei als unabhängig, das ist eine Vereinfachung.
  A8192/A1024 bei S = 2560: Median 1.34 [0.69; 2.37]
  A8192/B8192 bei S = 2560: Median 1.66 [0.59; 4.31]
  B8192/B1024 bei S = 2560: Median 1.05 [0.25; 3.61]
  Veränderungen standardisiert bei S = 2560: Median 1.28 [0.31; 6.06]
  A8192/A1024 bei S = 10240: Median 1.52 [1.11; 2.04]
  A8192/B8192 bei S = 10240: Median 1.92 [1.01; 3.64]
  B8192/B1024 bei S = 10240: Median 1.13 [0.50; 2.30]
  Veränderungen standardisiert bei S = 10240: Median 1.34 [0.62; 3.16]
J1 (Intervall A 8192 / A 1024 bei S = 10240 schließt 1 ein, P 0,55): nicht eingetroffen, [1,11; 2,04].

## Lesart (Fassung 2, nach Review am 19.10.2026 korrigiert)
In diesem Populationslauf steigt die gemessene Lernbarkeit zwischen Epoche 1024 und 8192. Die veränderte Zusammensetzung der Programmklassen ist eine plausible Erklärung. Ob darüber hinaus ein Anstieg bleibt, ist offen: Bei der Hauptkennzahl S = 2560 liegt der standardisierte Faktor bei 1,34 (Jeffreys, siehe unten) mit einem Intervall, das 1 einschließt. Eine vollständige Erklärung durch die Zusammensetzung ist damit nicht ausgeschlossen. Bei der Nebenkennzahl S = 10240 schließt das Intervall 1 aus, das beruht aber zu einem guten Teil auf der kleinen Gruppe x + 1 voll in A 1024. Innerhalb der Beinahe-Lösungen liegt er bei S = 10240 bei 1,22, ebenfalls mit Intervall über 1. Gleichheit innerhalb der Beinahe-Lösungen zwischen A und B (Z3) ist mit einem Treffer in B nicht belastbar.
Eine Verschiebung zwischen Programmklassen ist ebenfalls evolutionäre Veränderung und kann selbst Auslese nach Lernbarkeit sein. Beinahe-Lösungen, die in der 2x-Nische 2x lernen, bekommen die volle Erfolgschance. Ihre Zunahme könnte also daher kommen, oder aus Einwanderung aus der x + 1-Nische, wo das Verdecken sie im Erbgut bestehen lässt. Ob ein Baldwin-Effekt vorliegt, entscheidet erst der Zusammenhang zwischen Lernen, Fortpflanzungserfolg und Veränderung des vererbten Erbguts. Dafür braucht es Herkunfts- und Nachkommensdaten.
Hypothese aus dem Review: Lernen könnte Varianten erhalten, die für die aktuelle Aufgabe unvollkommen, für eine spätere aber günstige Ausgangspunkte sind. Nicht geprüft.
Alle Aussagen gelten nur für je einen Populationslauf (Seed 1).

## Korrekturhinweis
Fassung 2 sagte, die Zusammensetzung erkläre einen Teil, und gab für die Standardisierung Bootstrap-Intervalle an, die bei Gruppen mit 0 Treffern zu eng sind. Fassung 3 korrigiert beides. Fassung 1 sagte, der Unterschied gehe auf die Zusammensetzung zurück und nicht auf Auslese innerhalb einer Klasse, und stellte Zusammensetzung dem Baldwin-Effekt gegenüber. Beides ging weiter als die Daten. Fassung 1 bleibt als frühere Artefaktversion erhalten.
