# stufe3_konkurrenz_ERGEBNIS.md

Geschrieben am 28.10.2026 gegen 05:48 Uhr. Vorhersage: stufe3_konkurrenz_VORHERSAGE.md (Teil A). Daten: Schnappschüsse von Nische 4 aus stufe3_beinahe nach 256, 512, 768 und 1024 Epochen, 12 Arme. Skript stufe3_konkurrenz.py, Laufzeit lokal etwa 25 s. Rohausgabe in konkurrenz_ergebnis.json und konkurrenz_log.txt.

Korrekturhinweis (Fassung 2, 28.10.2026, nach Review): Zwei Aussagen sind enger gefasst. (a) Dass das Lernen „im Wesentlichen die Lücke bei x = 0 schließt“, folgt aus den Gesamtquoten nicht. Bei V256 muss es zusätzlich genetisch schwache Programme retten. (b) Ein Abstand von 9 bis 14 Stellen zu V schließt eine Abstammung von V nicht aus. Fassung 1 bleibt als stufe3_konkurrenz_ERGEBNIS_fassung1.md erhalten.

## Hauptbefund

In allen 12 Armen beherrschen Genome die Nische, die 15 der 16 Eingaben richtig beantworten und nur bei x = 0 falsch liegen („Nullfall“). Sie kopieren alle. Bei Epoche 512 stellen sie ohne Lernen 87 bis 88 % der Nische, mit Lernen 68 bis 92 %. Ohne Lernen sinkt der Anteil danach auf 80 bis 86 %. Eine Ausnahme ist V0_s22: Dort übernehmen ab Epoche 768 volle Löser, und der Nullfall fällt bis Epoche 1024 auf 1 %. Alle 120 erfassten häufigsten Genome (je Arm und Schnappschuss die 10 häufigsten) haben selfrep1 = 64 mit Partnerseed 4242, und alle kopieren auch mit allen 8 weiteren Partnerseeds.

Die häufigsten Nullfall-Genome gehören zu drei Formen:
- B selbst und Varianten im Abstand 1 bis 4 zu B,
- in den V-Armen V mit geänderter Stelle 14, Abstand 1 zu B und zu V. Damit ist genau die Änderung wieder rückgängig gemacht, die V vollständig macht.
- eine Zwillingsform im Abstand 18 bis 20 zu B. Sie tritt fast immer mit nahezu derselben Häufigkeit auf wie ihr Gegenstück, etwa 805 neben 801 oder 1011 neben 1010. Nachtrag (geprüft nach Sicht der Daten): Die häufigste Zwillingsform in B0_s21 bei Epoche 256 ist genau B mit umgedrehter Reihenfolge der Stellen 10 bis 53. Das passt zur Spiegelung aus stufe3_spiegel. Für die anderen Zwillinge habe ich das nicht geprüft.

## Werte bei Epoche 512

k: Zahl richtiger Eingaben, gemittelt über alle 16384 Genome der Nische. Voll: Anteil mit k = 16. Erwartet: Mittelwert von C(k,3)/C(16,3), also die Bestehensquote, die allein aus den Genomen folgt. Gemessen: Bestehensquote aus der Messreihe derselben Epoche.

| Arm | Epoche | k Mittel | voll | Nullfall | erwartet | gemessen |
|---|---|---|---|---|---|---|
| B0_s21 | 512 | 13.52 | 0.018 | 0.882 | 0.734 | 0.742 |
| B0_s22 | 512 | 13.60 | 0.037 | 0.867 | 0.741 | 0.741 |
| B0_s23 | 512 | 13.53 | 0.019 | 0.880 | 0.735 | 0.734 |
| B256_s21 | 512 | 13.81 | 0.007 | 0.911 | 0.748 | 0.942 |
| B256_s22 | 512 | 13.95 | 0.007 | 0.922 | 0.756 | 0.945 |
| B256_s23 | 512 | 13.77 | 0.008 | 0.908 | 0.746 | 0.940 |
| V0_s21 | 512 | 13.48 | 0.025 | 0.872 | 0.733 | 0.741 |
| V0_s22 | 512 | 13.64 | 0.027 | 0.880 | 0.742 | 0.742 |
| V0_s23 | 512 | 13.53 | 0.026 | 0.872 | 0.735 | 0.734 |
| V256_s21 | 512 | 12.87 | 0.008 | 0.844 | 0.694 | 0.939 |
| V256_s22 | 512 | 10.73 | 0.008 | 0.694 | 0.571 | 0.939 |
| V256_s23 | 512 | 10.61 | 0.007 | 0.684 | 0.562 | 0.941 |

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| K1 | V0, 512: Nullfall ≥ 50 % in 3 von 3 | 0,50 | erfüllt, 3 von 3 (87 bis 88 %) |
| K2 | Ohne Lernen, 1024: erwartet und gemessen höchstens 0,03 auseinander, 6 von 6 | 0,70 | erfüllt, 6 von 6 (größte Abweichung 0,003) |
| K3 | Mit Lernen, 512: gemessen mindestens 0,3 über erwartet, 6 von 6 | 0,70 | nicht erfüllt, 2 von 6 |
| K4 | Ohne Lernen, 512: Mehrheit der 5 häufigsten kopiert, mindestens 5 von 6 | 0,60 | erfüllt, 6 von 6 |
| K5 | 512: mittleres k mit Lernen kleiner als ohne, 6 von 6 Paaren | 0,60 | nicht erfüllt, 3 von 6 |
| K6 | 512: Nullfall bei V0 häufiger als bei V256, 3 von 3 | 0,60 | erfüllt, 3 von 3 |

4 von 6 erfüllt, erwartet waren nach den Wahrscheinlichkeiten etwa 3,7.

K3: Bei B256 liegt die gemessene Quote nur 0,19 bis 0,21 über der genetischen Erwartung, bei V256 0,25 bis 0,38. Was das Lernen im Einzelnen ausgleicht, zeigen die Gesamtquoten nicht. Bei B256 passt der Abstand dazu, dass vor allem die Lücke bei x = 0 geschlossen wird. Bei V256 reicht das nicht. Dort haben 15 bis 31 % der Genome höchstens eine richtige Antwort, und trotzdem liegt die Bestehensquote bei 0,94. Das Lernen muss dort also auch genetisch schwache Programme retten. Gemessen ist das nicht, dafür müsste man die Arbeitskopien einzeln auswerten. K5: Bei V ist das mittlere k mit Lernen kleiner (3 von 3), bei B dagegen größer (0 von 3).

## Was daraus folgt

1. Ohne Lernen erklären die Genome die Bestehensquote vollständig. Die Quote von etwa 0,73 kommt vom Nullfall: Rund 88 % der Genome bestehen mit 0,8125, dazu kommen wenige volle Löser und wenige schwache Genome. Die Konkurrenz erreicht also mit einer unvollständigen genetischen Lösung eine hohe Prüfleistung. Das stützt den Einwand aus dem Review.
2. Mit Lernen besteht dieselbe Konkurrenz fast immer, mit Quoten von 0,93 bis 0,94, weil die Arbeitskopien x = 0 nachlernen. In den V256-Armen halten sich außerdem genetisch schwache, kopierende Genome: Bei Epoche 512 haben 15 bis 31 % höchstens eine richtige Antwort. Mit Lernen können also auch genetisch deutlich schlechtere Kopierer bestehen. Bei B256 sind es nur 7 bis 8 %.
3. Warum verliert der volle Löser auch ohne Lernen in 2 von 3 V0-Armen, obwohl er mit 1,0 statt 0,8125 besteht? Das klärt diese Auswertung nicht. Der Nullfall ist zahlenmäßig weit vorn, sobald die Bestehensquote steigt. Ob er schneller kopiert, ob V häufig an Stelle 14 zurückmutiert oder ob die Zwillingsbildung eine Rolle spielt, ist offen. Klar ist nur, dass bei gleicher Kopierfähigkeit im Einzeltest ein Vorsprung in der Bestehensquote nicht ausreicht. Bestehen und Vermehrung sind verschiedene Größen.
4. In V0_s22 übernehmen andere vollständige Genotypen, 9 bis 14 Stellen von V entfernt. Es sind weder V noch V mit geänderter Stelle 14. Eine Abstammung von V ist damit nicht ausgeschlossen. Belegt ist nur, dass andere Genotypen übernehmen, nicht woher sie kommen.

## Grenzen

Vier Zeitpunkte, keine Abstammung. Bei V256 fehlt ein Zustand vor dem Gipfel. Kopierfähigkeit ist hier nur im Einzelpaartest gemessen. Die häufigsten 10 Genome je Schnappschuss decken jeweils nur einen Teil der Nische ab.

## Mögliche nächste Schritte (nicht freigegeben)

- Teil B wie vorgeschlagen: Neulauf der drei V0-Arme mit Schnappschüssen alle 16 Epochen, je etwa 6 Minuten. Zuerst prüfen, ob die Messreihe genau wiederholt wird.
- Direkter Konkurrenztest: V gegen V mit geänderter Stelle 14 in einer sonst gleichen Nische, mit und ohne Lernen. Gemessen würden Bestehen, ausgelöste Interaktionen und tatsächliche Kopien getrennt.
