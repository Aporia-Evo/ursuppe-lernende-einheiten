# invasion_ERGEBNIS.md

Vorhersage: invasion_VORHERSAGE.md, Fassung 1 vor dem Lauf, Nachtrag um 10:53 Uhr vor Sicht der Ergebnisse. Gerechnet auf dem Hub am 21.10.2026 von 08:44 bis 11:40 UTC, 12 Läufe, alle ohne Fehler. Gezählt wurde auf dem Hub (zaehlen.py). Rohdaten lokal unter seeds\invasion (zaehlung.json, task_log.csv und Checkpoint 2560 je Lauf). Tabelle: invasion_tabelle.csv.

Hinweis: Die Zählung bei 2048 stammt aus dem Checkpoint nach der ersten Epoche. Der Startzustand wird dort überschrieben. Die Häufigkeit liegt deshalb bei 0,245 bis 0,249 statt genau 0,25.

## Ergebnis bei Epoche 2560 (je Paar: Kandidat / Eltern-N)

| Kandidat | Seed | Familie in 2x in Prozent | Bestand gelernter 2x in Prozent (Mittel 2048 bis 2560) | Familie in x + 1 in Prozent | Anteil mit erhaltenem Baustein |
|---|---|---|---|---|---|
| 768 | 2 | 1.32 / 1.18 | 0.242 / 0.051 | 1.05 / 1.37 | 0.94 |
| 768 | 102 | 0.54 / 1.13 | 0.162 / 0.036 | 0.51 / 2.21 | 1.00 |
| 768 | 202 | 1.30 / 3.91 | 0.221 / 0.041 | 0.96 / 5.46 | 0.90 |
| 277 | 2 | 0.04 / 1.98 | 0.086 / 0.050 | 0.26 / 2.11 | 0.27 |
| 277 | 102 | 0.40 / 1.41 | 0.064 / 0.038 | 0.39 / 1.50 | 0.67 |
| 277 | 202 | 0.40 / 3.11 | 0.073 / 0.040 | 0.37 / 3.81 | 0.74 |

Verlauf: Alle 12 eingesetzten Familien fallen in der 2x-Nische von etwa 25 Prozent auf 0 bis 4 Prozent, den größten Teil davon schon in den ersten 128 Epochen. Die Linie mit dem höchsten Endwert ist N768 mit Seed 202 (3,9 Prozent).

## Abgleich

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| I1 | Bestand gelernter 2x im C-Arm höher als im N-Arm, alle 6 Paare | 0,85 | erfüllt, C768 4,5- bis 5,4-mal, C277 1,7- bis 1,8-mal |
| I2 | Häufigkeit in 2x bei 2560 im C-Arm höher, alle 6 Paare | 0,35 | nicht erfüllt, nur 1 von 6 (C768, Seed 2: +0,14 Prozentpunkte) |
| I3 | mittlerer Unterschied C minus N mindestens 0,05 | 0,25 | nicht erfüllt, Mittel -0.0145, also C schlechter |
| I4 | in mindestens 6 von 12 Läufen Häufigkeit unter 0,25 | 0,50 | erfüllt, in allen 12 |
| I5 | Baustein in allen 6 C-Läufen zu über 90 Prozent erhalten | 0,70 | nicht erfüllt. C768: 0,94, 1,00, 0,90. C277: 0,27, 0,67, 0,74 |
| I6 | bei C768 mindestens ein Drittel der Treffer in den ersten 1024 Versuchen | 0,40 | erfüllt, 31 von 89 (35 Prozent), siehe Lernkurve vom 21.10.2026 |

## Lesart

Gezeigt, für den Seed-2-Lauf bei Epoche 2048 und diese beiden Kandidaten:

1. Die Kandidaten nutzen ihre Fähigkeit in der Suppe tatsächlich. Sie erzeugen in der 2x-Nische deutlich mehr gelernte 2x-Lösungen als ihr Eltern-N, in allen 6 Paaren.
2. Daraus folgt kein Auslesevorteil. Bei C768 ist die Häufigkeit gleich oder kleiner als bei N768 (+0,1, −0,6, −2,6 Prozentpunkte). C277 schneidet in allen drei Paaren schlechter ab als N277.
3. Bei C277 geht der Baustein in vielen Nachkommen verloren. Ein Viertel bis drei Viertel der Linie trägt bei 2560 wieder das Gerüst seines Eltern-N. Das deutet darauf hin, dass Bänder ohne die eingesetzten '+' in dieser Linie erfolgreicher sind. Ob das an der Ausrichtung liegt, die bei 277 die genetische x + 1-Leistung kostet, ist nicht geprüft.
4. Alle eingesetzten Linien, auch die Eltern-N, werden von den heimischen Programmen des Seed-2-Laufs stark verdrängt. Der Test misst deshalb Unterschiede im Rückgang, nicht im Wachstum.

Deutung, nicht bewiesen: Die bessere 2x-Lernbarkeit bringt mehr Erfolge, aber zu wenige, um gegen andere Unterschiede zu zählen. Nach der Lernkurve lernt C768 2x in den ersten vier Lebensepochen in weniger als 1 Prozent der Leben. Kleine Nachteile wiegen offenbar schwerer: bei x + 1 nach 256 Versuchen bis zu 0,015, und die fehlende genetische x + 1-Leistung bei Geburt. Das passt zu der Lesart, dass die Suppe den schweren Schritt zu selten belohnt. Ein Ausbleiben des Vorteils legt seine Ursache aber nicht fest. Möglich sind auch Unterschiede beim Kopieren zwischen den tatsächlichen Bewohnern oder in der Nachbarschaft.

Nicht gezeigt: ob eine seltene Variante sich etablieren würde, ob das für andere Ausgangszustände gilt, und ob sich solche Kombinationen von selbst bilden.

## Folgerung für die Hauptfrage

Mit Lernen wird in dieser Suppe die leichte Aufgabe genetisch übernommen. Die schwere wird nicht übernommen, und auch ein konstruiertes Programm, das beide Vorteile verbindet, setzt sich nicht durch. Das Hindernis liegt damit nach unserem Stand weniger in der Entstehung solcher Programme als darin, dass die Suppe ihre Fähigkeit kaum belohnt. Der nächste Hebel ist deshalb die Belohnungsstruktur der Aufgaben. Das entspricht Schritt 1 und 2 in scope_ml_ki.md.
