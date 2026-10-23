# stufe3_zweig_ERGEBNIS.md

Korrekturhinweis, Fassung 2 vom 23.10.2026 13:14: Nach dem Review vom 23.10. sind zwei Formulierungen enger gefasst, die Regelzeile und der Schluss der Nachauswertung. Im Chat hatte ich außerdem geschrieben, Bitgewinne beschleunigten den Verlust. Das ist nur eine Vermutung. Fassung 1 bleibt als frühere Version erhalten, die Zahlen sind unverändert.

Geschrieben 23.10.2026 12:23. Vorhersage: stufe3_zweig_VORHERSAGE.md (23.10.2026 10:39). Gerechnet auf dem Hub mit 16 Threads in 92 Minuten: Zweige 59 Minuten, Zielsuche an 19656 Zuständen 33 Minuten. Rohdaten in ursuppe_2b\stufe3_zweig_lauf\zweig_out\zweig.npz, Auswertung mit stufe3_zweig_auswertung.py nach stufe3_zweig_auswertung.json.

## Kurzfassung

Nach den festgelegten Regeln liegt der Verlust an Zielmöglichkeiten am weiteren Suchprozess und nicht an der ersten Verbesserung. Die erste Verbesserung lässt die Zahl der Zielprogramme sofort im Median unverändert. In 48 Prozent der Fälle erhöht sie sie sogar. Ob man sie annimmt oder verwirft, macht nach 4096 weiteren Versuchen keinen gerichteten Unterschied. Beide Zweige verlieren rund drei Viertel ihrer Zielprogramme.

## Prüfungen

- Das Nachspielen gibt in allen 2016 Leben dieselben Programme wie spur2 an allen Schnappschüssen vor dem Abbruch, insgesamt 15186 Schnappschüsse.
- E1 trat in 1260 Leben auf, das sind genau die Leben mit höheren Bits am Ende in spur2. N1 trat in allen 2016 Leben auf.

## Zahlen

Erste Verbesserung E1: Zeitpunkt im Median nach 48 Versuchen (Quartile 16 und 1344). 20 Prozent liegen auf einer Wegstelle. Der Bitgewinn beträgt im Median 15, bei 547 von 1260 Ereignissen genau 15.

Verschiedene Zielprogramme bei E1 (Median): vor 658, a sofort 693, a nach 1024 Versuchen 191, r nach 1024 Versuchen 125, a nach 4096 Versuchen 120, r nach 4096 Versuchen 84. Das Verhältnis zu vorher (Median): a sofort 1,00, a 1024 0,38, r 1024 0,41, a 4096 0,24, r 4096 0,25. Ohne jedes Ziel: a sofort 0,2 Prozent, nach 1024 Versuchen in beiden Zweigen etwa 17 Prozent.

Paarvergleich bei E1 nach 4096 Versuchen: a kleiner als r in 251, gleich in 727, a größer als r in 282 Paaren. Nach 1024 Versuchen 276, 625 und 359.

Kontrolle N1, erste neutrale Befehlsklassenänderung: Zeitpunkt im Median nach 14 Versuchen. Zielprogramme (Median) vor 782, a sofort 541, nach 4096 Versuchen in beiden Zweigen 80. Das Verhältnis a sofort hat den Median 1,00, aber 5,2 Prozent sind sofort ohne Ziel, und 14,6 Prozent verlieren sofort mehr als die Hälfte. Bei E1 sind es 11,6 Prozent. Paarvergleich nach 4096 Versuchen: 201, 1686 und 129.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| Z0 | Nachspielen gleich spur2 | 0,95 | erfüllt, 2016 von 2016 |
| Z1 | E1 in 1200 bis 1300 Leben | 0,90 | erfüllt, 1260 |
| Z2 | Median q(a sofort) bei E1 höchstens 0,5 | 0,60 | verfehlt, 1,00 |
| Z3 | Median q(a sofort) bei N1 mindestens 0,8 | 0,60 | erfüllt, 1,00 |
| Z4 | Mann-Whitney E1 kleiner als N1 sofort, p < 0,01 | 0,65 | verfehlt, p = 1,0 |
| Z5 | E1 a sofort ohne Ziel in mindestens 10 Prozent | 0,50 | verfehlt, 0,08 Prozent |
| Z6 | Regel 2, mindestens 60 Prozent a < r | 0,55 | verfehlt, 19,9 Prozent (47 Prozent ohne Gleichstände) |
| Z7 | Median r 4096 / vor bei E1 höchstens 0,5 | 0,55 | erfüllt, 0,25 |
| Z8 | Median Bitgewinn E1 mindestens 2 | 0,50 | erfüllt, 15 |

Regeln: Sofortwirkung nein. Regel 2 nicht erfüllt, es gibt also keinen gerichteten Unterschied der Zielanzahl nach 4096 Versuchen. Unterschiede zwischen einzelnen Paaren oder im zeitlichen Verlauf schließt das nicht aus. Prozess statt Einzelmutation ja.

## Nachauswertung, post hoc

Der Zweig r gewinnt nach dem Verwerfen meist selbst bald Bits. Bei E1 liegen die Bits in r nach 1024 Versuchen im Mittel bei 96,5, vorher bei 84,9. Die Regel trennt also nicht zwischen Bitgewinnen und neutraler Drift im weiteren Prozess. Deshalb habe ich die Zweige nach weiterem Bitgewinn aufgeteilt (stufe3_zweig_nachauswertung.json). Verhältnis der Zielprogramme zu vorher, Median:
- E1, Zweig r ohne weiteren Bitgewinn: 1,00 nach 1024 (286 Leben) und 1,00 nach 4096 (233 Leben). Mit Bitgewinn: 0,23 und 0,16.
- E1, Zweig a ohne weiteren Bitgewinn nach der ersten Verbesserung: 0,38 nach 1024 und 0,21 nach 4096.
- N1, beide Zweige ohne Bitgewinn: 0,53 bis 0,61 nach 1024 und 0,21 bis 0,26 nach 4096. Mit Bitgewinn: 0,21 bis 0,24.

Das Bild ist gemischt. Ohne jeden Bitgewinn gehen Ziele auch verloren, bei N1 nach 4096 Versuchen fast genauso stark wie mit Bitgewinn. Nach 1024 Versuchen ist der Verlust in der Gruppe mit Bitgewinn größer. Dass Bitgewinne den Verlust beschleunigen, ist damit nur eine Vermutung, denn die Gruppen sind nach dem späteren Verlauf gebildet und belegen keinen kausalen Effekt. Die 233 E1-Leben, deren r-Zweig gar nichts gewinnt und alle Ziele behält, sind eine Auswahl. Vermutlich wird dort überhaupt wenig angenommen, aber das ist nicht geprüft.

## Deutung, vorläufig

1. Die Hypothese aus dem Review zu spur2, die Bitbewertung bevorzuge ungeeignete Zwischenleistungen, bestätigt sich für die erste Verbesserung nicht. Die erste Verbesserung zerstört keine Zielmöglichkeiten. Sie schadet sofort sogar seltener als eine neutrale Befehlsänderung.
2. Der Zusammenhang zwischen Bitgewinn und Zielverlust in spur2 ist damit nicht als Wirkung einzelner Verbesserungen belegt. Er kann auch daher kommen, dass Leben mit Bitgewinnen auch sonst mehr Änderungen annehmen.
3. Der Verlust entsteht über die Folge angenommener Änderungen, und auch neutrale Änderungen tragen deutlich dazu bei. Unter Regel A ist jede gleich bewertete Änderung frei, die das Kopieren erhält. Diese Änderungen sammeln sich an und verkleinern den Raum verträglicher Konstruktionen.

## Grenzen

- Ein Seed, ein Checkpoint, 50 Bauformen.
- Nur das erste Ereignis je Art. E1 liegt meist sehr früh, im Median nach 48 Versuchen. Spätere Verbesserungen sind ungeprüft.
- ndist ist keine Erreichbarkeitswahrscheinlichkeit.
- Die Aufteilung nach Bitgewinn ist post hoc und vergleicht ausgewählte Leben.
