# stufe3_wettstreit_ERGEBNIS.md

Geschrieben am 28.10.2026 gegen 07:51 Uhr. Die Vorhersage steht in stufe3_wettstreit_VORHERSAGE.md. Ein Review vom 28.10. zu den vorab berichteten Zahlen ist eingearbeitet.

Skripte: stufe3_wettstreit_c.py (Teil C), stufe3_wettstreit_d.py (Teil D), stufe3_wettstreit_zwilling.py (Nachtrag). Alles lief lokal, Teil C in 15 s, Teil D in 222 s für 6 Arme.

Gleichheitsprüfung: 16 Epochen mit und ohne Erfassung ergaben byteweise gleiche Suppe und gleiche Bestehenswerte (wettstreit_d_test.json).

Rohdaten liegen in stufe3_beinahe_lauf: wettstreit_c.json, wettstreit/*.json, wettstreit/*.npz, wettstreit_d_log.txt.

## Hauptbefund

Untersucht wurden die vier Formen V, N und ihre Zwillinge. Ist eine davon Auslöser und läuft die Interaktion, bleibt der Auslöser unverändert. Der Partner wird durch den Zwilling des Auslösers ersetzt. Der Zwilling ist das Genom, bei dem die Reihenfolge der Stellen 10 bis 53 umgedreht ist. Das galt in allen 6 Armen für jede erfasste Interaktion zwischen zwei Plätzen der Nische 4, ohne Ausnahme. Gemessen ist das als Gleichheit des tatsächlich entstandenen Partnergenoms mit dem vorher berechneten Zwilling. Die Spiegelbeziehung ist damit für diese vier Formen gemessen und nicht bloß vorausgesetzt. Ob andere Kopierer der Suppe ebenso arbeiten, ist damit nicht gezeigt.

Der Zwilling von N löst die Aufgabe wie N, mit k = 15 und einem Fehler nur bei x = 0. Der Zwilling von V löst keine einzige Eingabe (k = 0). Die Änderung, die V vollständig macht, ist das `>` an Stelle 14. Im Zwilling steht es an Stelle 49 und wirkt dort nicht. Alle vier Formen kopieren mit allen 9 geprüften Partnerseeds (selfrep1 = 64). Funktion und Kopierfähigkeit der Zwillinge habe ich als Nachtrag geprüft, nach Sicht der Wettstreitdaten.

V kann die Aufgabe also lösen und Nachkommen erzeugen. Seine unmittelbaren Nachkommen verlieren aber die Aufgabenleistung. Daraus folgt eine methodische Lehre für die ganze Reihe: „Löst vollständig“ und „besteht den Kopiertest“ zusammen genügen nicht, um eine Vermehrung mit erhaltener Funktion nachzuweisen. Man muss auch prüfen, was beim Kopieren entsteht und welche Funktion dieses Produkt hat.

Gemessen wurde außerdem, wie oft eine Auslösung tatsächlich zu einer Interaktion führt: bei V 1,0, beim Zwilling von V 0,30, bei N und seinem Zwilling je 0,87. Die zugehörige Rechnung ist nur ein vereinfachtes Zweitypenmodell, keine gemessene Vermehrungsrate. Wenn eine Linie bei jeder Kopie zwischen den beiden Formen wechselt, ergibt sich als geometrisches Mittel für V √(1,0 · 0,3) ≈ 0,55 und für N 0,87. Dabei bleiben Eltern erhalten und Partner werden überschrieben. Für eine quantitative Wachstumsvorhersage müssten deshalb Begegnungen und Verluste berücksichtigt werden. Die Rechnung zeigt nur die Richtung.

Punktmutation ist für die Niederlage nicht nötig, das zeigen die Arme ohne Punktmutation. Dass Mutation unter normalen Bedingungen gar keinen Einfluss hat, folgt daraus nicht.

## Teil D je Arm

| Arm | erste Epoche ohne exaktes V | erste Epoche ohne V und Zwilling V | V Ende | Zwilling V Ende | N Ende | Zwilling N Ende | kopierend voll Ende (geschätzt) | kopierend Nullfall Ende (geschätzt) | gelaufene Auslösungen je Genom, V zu N |
|---|---|---|---|---|---|---|---|---|---|
| D_ohne_s31 | 140 | 141 | 0 | 1 | 7720 | 7793 | 0 | 15520 | 1.156 |
| D_mit_s31 | 110 | 118 | 0 | 0 | 1002 | 1029 | 4 | 14408 | 1.156 |
| D_ohne_s32 | 125 | 128 | 0 | 0 | 7824 | 7717 | 0 | 15558 | 1.156 |
| D_mit_s32 | 112 | 117 | 0 | 0 | 1164 | 1119 | 3 | 14396.5 | 1.157 |
| D_ohne_s33 | 121 | 121 | 2 | 2 | 7743 | 7750 | 2 | 15396.8 | 1.155 |
| D_mit_s33 | 116 | 116 | 0 | 0 | 909 | 921 | 2 | 14267.6 | 1.159 |

Ohne Punktmutation wird die Familie aus V und seinem Zwilling fast vollständig verdrängt. Ausgestorben ist sie in Nische 4 nicht. Sie fehlt dort zeitweise, taucht aber immer wieder in kleiner Zahl auf und steht am Ende bei 1, 0 und 4 Genomen. Ohne Mutation kann sie nur aus anderen Nischen zurückkommen, über die Paarung zwischen Nischen. Geprüft habe ich das nicht. Mit Punktmutation fehlt die Familie in Nische 4 ab Epoche 116 bis 118 bis auf wenige einzelne Epochen und steht am Ende in allen drei Seeds bei 0.

Abbildung (stufe3_wettstreit_verlauf.png): exakte Genome in Nische 4 für jeden der 3 Seeds. Mit Mutation sinken N und sein Zwilling, weil Punktmutationen neutrale Varianten erzeugen, die nach Identität als „sonst“ zählen. Der Funktion nach bleiben sie kopierende Nullfall-Löser, am Ende rund 14300.

## Teil C: Mutationsasymmetrie

Von 16320 Einzelersetzungen ergeben von V aus 9952 einen kopierenden vollen Löser und 333 einen kopierenden Nullfall, 252 davon an Stelle 14. Von N aus ergeben 27 Ersetzungen einen kopierenden vollen Löser: `>` an einer der Stellen 14 bis 28 oder `[` an einer der Stellen 30 bis 41. N und B verhalten sich gleich. Durch Punktmutation geht V mit 0,032 % je Genom und Epoche an den kopierenden Nullfall verloren. Die Asymmetrie ist vorhanden, aber zu schwach, um den Einbruch allein zu erklären.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| C1 | Stelle 14 von V: mindestens 200 von 255 ergeben Nullfall | 0,85 | erfüllt (252) |
| C2 | Von N aus 1 bis 20 Wege zu voll | 0,65 | nicht erfüllt (27) |
| C3 | Von V aus mindestens 1,5 % zum Nullfall | 0,75 | erfüllt (2,0 %) |
| C4 | Von V aus mindestens 50 % kopierend voll | 0,55 | erfüllt (61 %) |
| C5 | Verlust an den Nullfall unter 1 % je Genom und Epoche | 0,85 | erfüllt (0,032 %) |
| D1 | D_ohne: V nach 256 Epochen größer als N, 3 von 3 | 0,55 | nicht erfüllt (0 von 3; V 0 bis 2, N 7720 bis 7824) |
| D2 | D_mit: kopierend voll kleiner als kopierend Nullfall, 3 von 3 | 0,45 | erfüllt (3 von 3) |
| D3 | V als Auslöser, N als Partner: Partner danach in mindestens 50 % V | 0,50 | nicht erfüllt (0 von 37895, der Partner wird immer der Zwilling von V) |
| D4 | Verhältnis gelaufener Auslösungen je Genom V zu N zwischen 1,10 und 1,20 | 0,70 | erfüllt (1,155 bis 1,159) |
| D5 | Aus mindestens 1 % der von V ausgelösten Interaktionen geht ein Zwilling von V hervor | 0,40 | erfüllt (100 %) |

7 von 10 sind erfüllt, erwartet waren nach den Wahrscheinlichkeiten etwa 6,5. Bei D1 und D3 lag ich mit einer Grundannahme falsch: Ich hatte angenommen, ein Kopierer schreibe in der Regel sich selbst ab.

## Einordnung (Vermutungen, nicht geprüft)

1. Die Suppenbefunde aus stufe3_beinahe werden damit verständlich, bewiesen sind sie dadurch nicht. Die Gruppe der kopierenden vollen Löser wuchs dort nur, solange die Nische kaum bestand. Gegen Nichtbesteher, die nur mit 0,3 auslösen, kommt die Familie von V im vereinfachten Modell auf 0,55. Gegen die Nullfall-Familie mit 0,87 verliert sie.
2. Die Zwillingspaare mit fast gleicher Häufigkeit aus stufe3_konkurrenz lassen sich so erklären. Vermutlich gilt das auch für die umgedrehten Abschnitte aus stufe3_spiegel.
3. Dass beide Formen vollständig lösen, ist als notwendige Bedingung zu streng. Entscheidend ist, ob die beiden Formen zusammen im jeweiligen Wettbewerb bestehen. Eine schwächere Form kann unter manchen Bedingungen tragbar sein. Prüfbar ist das an den vollen Genotypen, die in V0_s22 übernommen haben.
4. Lernt die Arbeitskopie eines Zwillings von V die Aufgabe, entfällt dessen Nachteil. Das könnte die vielen genetisch schwachen Genome mit k ≤ 1 in V256 erklären, bei einer Bestehensquote von 0,94.
5. Der Wechsel zweier Formen bei der Vermehrung erinnert an Plus- und Minusstrang bei der RNA-Vermehrung. Das ist nur eine Analogie. Ob dieser Mechanismus in BFF-Suppen schon beschrieben ist, habe ich nicht geprüft.

## Grenzen

Untersucht sind ein Paar V und N, eine künstliche Startbesetzung im Verhältnis 50 zu 50 und 256 Epochen ohne Lernen. Die Spiegelregel ist nur für diese vier Formen und für Interaktionen innerhalb von Nische 4 gemessen. Die Rechnung mit dem geometrischen Mittel lässt Partnerverluste, räumliche Struktur und Zuwanderung außer Acht.
