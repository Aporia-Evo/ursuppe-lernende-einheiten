# Ergebnis: Nachauswertungen aus vorhandenen Daten (Kopierketten, Zerlegung, Nachkommen nach Alter)

Vorhersage: nachauswertung_VORHERSAGE.md, vor der Rechnung geschrieben. Alles post hoc zu den jeweiligen Läufen. Gerechnet am 19.10.2026.

## N-A Kopierketten über zwei Schritte (Mitschnitt, Leben ab Epoche 8320)
Kinder mit exakter Kopie eines anderen Bandes der 2x-Nische: 1156224. Davon sind 98.1% byteweise das umgedrehte Erbgut des Elternteils, 1.1% vorwärts gleich. Fast alle vorwärts gleichen sind Palindrome und damit auch umgedreht gleich (1.1% der Eltern sind Palindrome).
Enkel über zwei solche Schritte: 861092. Davon sind 96.3% byteweise gleich dem Großelternteil.
N1 (mindestens 90 % umgedreht, P 0,85): eingetroffen. N2 (mindestens 90 % der Enkel gleich dem Großelternteil, P 0,80): eingetroffen.
Lesart: Die Kopierlinien wechseln überwiegend die Ausrichtung und kehren nach zwei Kopien meist zur Ausgangsform zurück. Das ist kein neuer Befund. Die BFF-Folgearbeit arXiv 2607.01483 (Knierim und andere, 2026) beschreibt laut der Recherche vom 19.10.2026 solche Replikatoren. Das Review vom 19.10.2026 bestätigt das im Volltext (Abschnitt 2: Replikatoren, die sich umkehren und erst nach einer geraden Zahl von Ausführungen wieder eine identische Kopie erzeugen). Ich habe den Volltext nicht selbst gelesen.

## N-B Zerlegung der mittleren Lernbarkeit, A 1024 gegen A 8192 (Jeffreys, Median und 95 %)
S = 2560: Gesamtänderung 4.7e-04 [1.1e-04; 8.4e-04] je Leben, davon Zusammensetzung 1.9e-04 [3.5e-05; 3.0e-04], innerhalb der Klassen 2.8e-04 [-1.0e-04; 6.8e-04]. Wahrscheinlichkeit, dass der Teil Zusammensetzung größer ist: 0.34.
S = 10240: Gesamtänderung 1.4e-03 [7.8e-04; 2.1e-03], Zusammensetzung 8.1e-04 [6.0e-04; 9.8e-04], innerhalb 6.4e-04 [-3.9e-05; 1.3e-03]. Wahrscheinlichkeit Zusammensetzung größer: 0.67.
N3 (Zusammensetzung bei S = 2560 größer, P 0,60): nicht eingetroffen. Nach Punktwert ist der Teil innerhalb der Klassen größer, sein Intervall schließt aber 0 ein.
Lesart: Die Zusammensetzung trägt einen gesicherten Teil der Zunahme bei, das Intervall liegt über 0. Ein zusätzlicher Teil innerhalb der Klassen ist möglich und nach Punktwert ähnlich groß, aber nicht gesichert. Die Verschiebung zwischen Klassen ist selbst evolutionäre Veränderung. Ob Lernen sie verursacht hat, zeigt die Zerlegung nicht.

## N-C Nachkommen nach Alter abgeglichen (Mitschnitt)
Nachkommen je Band-Epoche, geschichtet nach Alter seit Geburt: fähige Bänder (ab dem ersten 2x-Lernerfolg) gegen nicht fähige (noch nicht oder nie erfolgreich).
Mantel-Haenszel-Verhältnis 2.58 [2.49; 2.68] (Greenland-Robins; Häufungen innerhalb derselben Kennung sind nicht berücksichtigt, das Intervall ist deshalb eher zu eng). Ohne Abgleich 2.48.
Beispiele: Alter 2 Epochen 0,25 gegen 0,085 Nachkommen je Epoche, Alter 10: 0,21 gegen 0,081, Alter 20: 0,24 gegen 0,078.
N4 (altersabgeglichen mindestens 1,5, P 0,70): eingetroffen.
Cluster-Bootstrap über Leben (Leben zufällig auf 2000 Gruppen verteilt, Gruppen gezogen, 2000 Wiederholungen, alle Beobachtungen einer Kennung bleiben zusammen): [2,50; 2,66]. Verwandte Leben sind dabei weiter als unabhängig behandelt.
Lesart: Der Nachkommenvorteil nach dem Lernerfolg bleibt nach dem Abgleich über das Alter seit Geburt bestehen. Andere Alters- und Expositionsunterschiede schließt dieser Abgleich nicht aus. Er ist im Modell teilweise vorgegeben, denn ein bestandener Test erhöht die Ausführungswahrscheinlichkeit von 0,3 auf 1,0. Der Vergleich zeigt, dass dieser Bonus auch in gezählte Nachkommen übergeht. Unterschiede zwischen Plätzen und Nachbarschaften schließt er nicht aus.

## Korrekturhinweis
Fassung 1 sprach von streng wechselnder Ausrichtung, schloss einen Alterseffekt allgemein aus und hatte für N4 nur ein Intervall ohne Berücksichtigung wiederholter Beobachtungen. Fassung 1 bleibt als frühere Artefaktversion erhalten.
