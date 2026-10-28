# stufe3_zyklus_ERGEBNIS.md

Geschrieben am 28.10.2026 gegen 08:34 Uhr. Die Vorhersage steht in stufe3_zyklus_VORHERSAGE.md. Skript: stufe3_zyklus.py, lokal in 3 s gerechnet. Rohausgabe: zyklus_ergebnis.json und zyklus_log.txt in stufe3_beinahe_lauf.

Korrekturhinweis (Fassung 2, 28.10.2026, nach Review): „Unabhängig vom Partner“ heißt jetzt „bei allen 9 geprüften Partnern gleich“. Außerdem ist die Folgerung für die Reihe enger gefasst. Fassung 1 bleibt als stufe3_zyklus_ERGEBNIS_fassung1.md erhalten.

## Hauptbefund

Die vollständigen Genotypen, die sich in V0_s22 und B0_s23 durchgesetzt haben, behalten ihre Aufgabenleistung über den ganzen Vermehrungszyklus. Das gilt für jedes der 20 geprüften Genome, mit jedem der 9 Partner:

- Der Auslöser bleibt unverändert.
- Das Produkt im Partner ist die Spiegelform, also das Genom mit umgedrehten Stellen 10 bis 53.
- Das Produkt löst die Aufgabe ebenfalls vollständig (k = 16).
- Kopiert das Produkt selbst, entsteht wieder das Ausgangsgenom (8 von 8 frischen Partnern).

V und N wurden zur Kontrolle mitgeprüft. Bei V ist das Produkt der Zwilling mit k = 0, bei N der Zwilling mit k = 15. Beide kehren über das Produkt zum Ausgangsgenom zurück. Die Spiegelbeziehung ist hier durch echte Interaktionen gemessen und nicht durch künstliches Umdrehen vorausgesetzt. Das Produkt war in jedem Fall bei allen 9 geprüften Partnern gleich.

Im Schnappschuss nach 1024 Epochen kommen Genom und Produkt fast gleich häufig vor, zum Beispiel 95 und 89 oder 94 und 90. Die häufigsten vollen Genome sind also jeweils Paare aus Original und Spiegelform.

Worin sich die erfolgreichen Genotypen von V unterscheiden: Alle 20 tragen ein `+` an Stelle 15 und ein `>` an Stelle 21. An den Spiegelstellen 48 und 42 stehen bei ihnen, wie schon bei V, ein `+` und ein `>`. Das Paar aus `+` und `>` steht damit auf beiden Seiten des umgedrehten Bereichs, und jede Form enthält es an denselben Stellen. Bei V dagegen steht die ergänzende Änderung, das `>` an Stelle 14, nur auf einer Seite. Ihre Spiegelstelle 49 trägt ein `a`. Welche Bytes für die Funktion im Einzelnen nötig sind, habe ich nicht geprüft. Gezeigt ist nur, was die 20 Genome gemeinsam haben.

## Tabelle

Anzahl: Häufigkeit im Schnappschuss nach 1024 Epochen. Produkt: Partnerhälfte nach der Interaktion mit Rauschpartner Seed 1. Abstand: Zahl der Stellen, an denen Produkt und Genom sich unterscheiden.

| Gruppe | Anzahl | k Genom | k Produkt | Produkt ist Spiegelform | Rückkehr | Anzahl Produkt im Schnappschuss | Abstand |
|---|---|---|---|---|---|---|---|
| V0_s22 | 95 | 16 | 16 | ja | 8/8 | 89 | 4 |
| V0_s22 | 89 | 16 | 16 | ja | 8/8 | 95 | 4 |
| V0_s22 | 66 | 16 | 16 | ja | 8/8 | 60 | 6 |
| V0_s22 | 64 | 16 | 16 | ja | 8/8 | 64 | 6 |
| V0_s22 | 64 | 16 | 16 | ja | 8/8 | 60 | 8 |
| V0_s22 | 64 | 16 | 16 | ja | 8/8 | 64 | 6 |
| V0_s22 | 62 | 16 | 16 | ja | 8/8 | 59 | 2 |
| V0_s22 | 61 | 16 | 16 | ja | 8/8 | 57 | 6 |
| V0_s22 | 60 | 16 | 16 | ja | 8/8 | 66 | 6 |
| V0_s22 | 60 | 16 | 16 | ja | 8/8 | 64 | 8 |
| B0_s23 | 94 | 16 | 16 | ja | 8/8 | 90 | 14 |
| B0_s23 | 90 | 16 | 16 | ja | 8/8 | 94 | 14 |
| B0_s23 | 42 | 16 | 16 | ja | 8/8 | 41 | 16 |
| B0_s23 | 41 | 16 | 16 | ja | 8/8 | 42 | 16 |
| B0_s23 | 17 | 16 | 16 | ja | 8/8 | 16 | 18 |
| B0_s23 | 16 | 16 | 16 | ja | 8/8 | 17 | 18 |
| B0_s23 | 13 | 16 | 16 | ja | 8/8 | 10 | 18 |
| B0_s23 | 12 | 16 | 16 | ja | 8/8 | 12 | 16 |
| B0_s23 | 12 | 16 | 16 | ja | 8/8 | 12 | 16 |
| B0_s23 | 10 | 16 | 16 | ja | 8/8 | 13 | 18 |

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| Z1 | V: Produkt ist der Zwilling mit k = 0, und P'' ist wieder V | 0,90 | erfüllt |
| Z2 | V0_s22: mindestens 8 von 10 Produkten voll | 0,60 | erfüllt (10 von 10) |
| Z3 | V0_s22: mindestens 8 von 10 kehren zurück | 0,70 | erfüllt (10 von 10) |
| Z4 | V0_s22: mindestens 8 von 10 Produkten sind die Spiegelform 10 bis 53 | 0,55 | erfüllt (10 von 10) |
| Z5 | B0_s23: mindestens 5 von 10 Produkten voll | 0,50 | erfüllt (10 von 10) |
| Z6 | Produkt in allen Fällen unabhängig vom Partner | 0,70 | erfüllt (gleich bei allen 9 geprüften Partnern) |

6 von 6 sind erfüllt, erwartet waren nach den Wahrscheinlichkeiten etwa 4.

## Einordnung

Der Befund stützt die Erklärung aus stufe3_wettstreit von der Gegenseite her. Durchgesetzt haben sich vollständige Lösungen, deren Spiegelform ebenfalls vollständig löst. V gehört nicht dazu, seine Spiegelform löst nichts. Für die Frage nach dem Entstehen und Erhalten genetischer Lösungen heißt das: Die frühere Erfolgsregel war unvollständig. Sie prüfte Aufgabenleistung und Kopierfähigkeit nur am Ausgangsprogramm, nicht an seinen Produkten. Das betrifft vor allem die Deutung der konstruierten Lösungen und ihrer kurzen Mutationswege, etwa in stufe3_umbau und stufe3_weg21. Diese Wege führen zunächst zu einem funktionierenden Individuum und nicht automatisch zu einer dauerhaft funktionierenden Familie. Die beidseitige Funktion ist an den ausgewählten erfolgreichen Genotypen gezeigt. Dass sich eine Lösung nur mit ihr halten kann, ist damit nicht gezeigt. Andere Zyklen oder andere Wettbewerbslagen könnten auch eine schwächere Form tragen.

Bewiesen ist damit nicht, dass die beidseitige Funktion der Grund für den Erfolg in V0_s22 war. Ebenso wenig ist gezeigt, dass sie notwendig ist. Gezeigt ist: Alle 20 geprüften erfolgreichen Genotypen haben sie, V hat sie nicht. Und im Wettstreit verliert V an genau dieser Stelle.

## Grenzen

Untersucht sind 20 Genome aus zwei Armen und einzelne Interaktionen mit künstlichen Partnern außerhalb der Suppe. Die Auswahl umfasst die häufigsten vollen Genome, Original und Spiegelform zählen deshalb oft beide mit. Es sind also weniger als 20 unabhängige Fälle, etwa 10 Paare.
