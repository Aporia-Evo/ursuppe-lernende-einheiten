# stufe3_zyklus_VORHERSAGE.md

Geschrieben am 28.10.2026 gegen 08:10 Uhr, vor jeder Rechnung dieses Versuchs. Den Anlass gibt ein Review zu stufe3_wettstreit. Die Frage lautet: Erhalten die vollständigen Genotypen, die sich in V0_s22 durchgesetzt haben, ihre Aufgabenleistung über einen ganzen Vermehrungszyklus? Bei V ist das nicht der Fall. Gerechnet wird erst nach Freigabe durch den Nutzer. Es gibt keinen neuen Suppenlauf.

## Methode

Ich wähle die 10 häufigsten Genome mit k = 16 aus n4_1024 von V0_s22. Als zweite Gruppe nehme ich die 10 häufigsten mit k = 16 aus n4_1024 von B0_s23, dort ist die Zahl der kopierenden Löser spät auf 624 gestiegen. Zur Kontrolle kommen V und N dazu.

Für jedes Genom X läuft eine echte Interaktion wie in soup3.interact. Das Band X‖P wird mit evaluate und 8192 Schritten ausgeführt. Der Partner P ist eines von 8 Rauschbändern (Seeds 1 bis 8, erzeugt wie in selfrep1) oder N. Gespeichert werden beide entstehenden Hälften. Dabei wird geprüft:
1. ob X unverändert bleibt,
2. die Aufgabenleistung k (2x+1, STEPS 4096) des Produkts P', also der neuen zweiten Hälfte,
3. ob P' gleich X mit umgedrehten Stellen 10 bis 53 ist,
4. ob P' gleich X ist.
Danach läuft P' als Auslöser mit einem frischen Rauschpartner, Seed 101 bis 108. Geprüft wird, ob das Produkt P'' wieder X ist.

Berichtet werden je Genom die Häufigkeit im Schnappschuss, k von X, k von P', der Anteil der Partner mit gleichem P', die Spiegelbeziehung, die Rückkehr und die Häufigkeit von P' im selben Schnappschuss.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| Z1 | V: Mit allen 9 Partnern ist P' der Zwilling von V mit k = 0. P'' ist wieder V | 0,90 |
| Z2 | V0_s22: Bei mindestens 8 der 10 Genome ist P' (Partner Seed 1) selbst ein voller Löser (k = 16) | 0,60 |
| Z3 | V0_s22: Bei mindestens 8 der 10 Genome ist P'' gleich X | 0,70 |
| Z4 | V0_s22: Bei mindestens 8 der 10 Genome ist P' gleich X mit umgedrehten Stellen 10 bis 53 | 0,55 |
| Z5 | B0_s23: Bei mindestens 5 der 10 Genome ist P' ein voller Löser | 0,50 |
| Z6 | Bei allen geprüften Genomen hängt P' nicht vom Partner ab (gleiches P' für alle 9 Partner) | 0,70 |

## Grenzen

Einzelne Interaktionen mit künstlichen Partnern, außerhalb der Suppe. Damit ist nur gezeigt, was ein Genom erzeugt, nicht wie oft es in der Suppe dazu kommt. Die Auswahl der häufigsten Genome kann Zwillinge enthalten. Das wird mitberichtet.
