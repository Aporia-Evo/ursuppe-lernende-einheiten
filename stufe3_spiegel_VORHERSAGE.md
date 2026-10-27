# stufe3_spiegel_VORHERSAGE.md

Geschrieben am 25.10.2026 am Abend, vor jeder Rechnung. Freigabe durch den Nutzer („ja, so testen“). Es ist eine Offline-Prüfung an vorhandenen Schnappschüssen aus stufe3_nische3, ohne neuen Suppenlauf.

## Fragen

1. Wie rechnen die kopierfähigen genetischen 2x+1-Löser? Welche Teile sind nötig?
2. Woher kommt die umgedrehte Bausteinkopie `]<++>-[<` an den Stellen 50 bis 57? Entsteht sie nur dort, wo sie für 2x+1 ausgelesen wird, oder auch ohne diesen Druck?

## Methode

Teil A, Ausschaltversuche: Ich nehme das häufigste kopierfähige 2x+1-Genom je Arm aus stufe3_nische3_nach3.json, also K256_s11 bis s14 und K0_s14, zusammen 5 Programme. Für jedes werden Varianten gebaut und auf allen 16 Eingaben ausgewertet (out_row, 4096 Schritte), dazu selfrep1:
- original,
- vorderer Baustein (Stellen 6 bis 13) durch `a` ersetzt,
- hinteres Stück (Stellen 50 bis 57) durch `a` ersetzt,
- jeder Befehl im Füllbereich (Stellen 14 bis 49) einzeln durch `a` ersetzt.
Berichtet werden die Ausgabevektoren und die Funktion, soweit sie zu einer der Stufen 0, 1, 2, 8, 9 passt.

Teil B, Häufigkeit des Stücks: In den Schnappschüssen der Nischen 3 und 4 (256, 512, 768, 1024) aller 12 Arme wird gezählt, wie viele Genome an den Stellen 50 bis 57 die Befehlsklassen von `]<++>-[<` tragen. Zusätzlich wird gezählt, wie viele Genome die Zeichenfolge `<++>-[<]` an beliebiger Stelle enthalten.

Ort: lokal, Sekunden.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| S1 | Ohne das hintere Stück ist bei allen 5 Programmen die Ausgabe nicht mehr 2x+1 | 0,75 |
| S2 | Ohne den vorderen Baustein ist bei allen 5 Programmen die Ausgabe nicht mehr 2x+1 | 0,80 |
| S3 | Ohne das hintere Stück rechnen mindestens 3 der 5 Programme 2x | 0,50 |
| S4 | Das Stück kommt nach 1024 Epochen auch in Nische 3 vor, mit mindestens einem Genom in mindestens 2 der 8 K-Arme | 0,50 |
| S5 | In Nische 4 steigt die Zahl der Genome mit dem Stück in den K256-Armen von 256 zu 1024 in allen 4 Armen | 0,70 |
| S6 | In den E256-Armen kommt das Stück in keiner Nische und zu keinem Zeitpunkt vor | 0,90 |

Zu S4: Wenn das Stück durch den Kopiermechanismus entsteht, sollte es auch in Nische 3 auftauchen, wo 2x-Kopierer zugewandert sind, es für 2x+1 aber keinen Vorteil gibt.

## Grenzen

Nur je ein Programm pro Arm. Ausschalten durch `a` kann auch Nebenwirkungen haben, etwa veränderte Klammerpaare. Teil B misst Häufigkeiten, keine Abstammung.
