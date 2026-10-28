# stufe3_symmetrie_ERGEBNIS.md

Geschrieben am 28.10.2026 gegen 09:16 Uhr. Die Vorhersage steht in stufe3_symmetrie_VORHERSAGE.md. Das Skript stufe3_symmetrie.py lief lokal in 5 s. Rohausgabe: symmetrie/pruefung.json und symmetrie_log.txt in stufe3_beinahe_lauf.

Korrekturhinweis (Fassung 2, 28.10.2026, nach Review): Statt „Familie“ steht jetzt „reproduzierbarer Zweiformenzyklus in den geprüften Interaktionen“. Ergänzt ist außerdem, dass der Befund die Erklärung über den Vermehrungszyklus nicht widerlegt. Fassung 1 bleibt als stufe3_symmetrie_ERGEBNIS_fassung1.md erhalten.

## Ergebnis

V2 ist V mit einem zusätzlichen `>` an Stelle 49. V2 löst 15 von 16 Eingaben und liegt nur bei x = 0 falsch. Das zweite `>` macht also die Ergänzung von V wieder zunichte. Funktional ist V2 ein Nullfall wie N.

- V2 kopiert, selfrep1 = 64 mit allen 9 Partnerseeds.
- Der Auslöser bleibt bei allen 9 Partnern erhalten.
- Das Produkt ist die Spiegelform (Stellen 10 bis 53 umgedreht) und bei allen 9 Partnern gleich. Es löst ebenfalls 15 von 16, falsch nur bei x = 0.
- Die Rückkehr zu V2 gelingt mit 8 von 8 frischen Partnern.

Die Bedingung für Schritt 3 ist nicht erfüllt, deshalb lief kein Wettstreit. Der einfache symmetrische Eingriff erhält die Funktion nicht. Er ergibt einen reproduzierbaren Zweiformenzyklus, beide Formen sind dabei Nullfall. Gezeigt ist das nur in den geprüften Interaktionen, die Stabilität in der Population wurde nicht getestet. Die Spiegelung erhält hier den Vermehrungszyklus, die gewünschte Rechnung erhält sie nicht. Die Erklärung über den Vermehrungszyklus wird durch den gescheiterten Eingriff nicht widerlegt. Er konnte sie im Wettbewerb gar nicht prüfen, weil die vollständige Funktion schon vorher fehlte.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| S1 | V2 löst 16 von 16 | 0,50 | nicht erfüllt (15 von 16) |
| S2 | V2 kopiert mit allen 9 Seeds, Auslöser bleibt erhalten | 0,70 | erfüllt |
| S3 | Produkt löst 16 von 16, Rückkehr zu V2 | 0,40 | nicht erfüllt (Produkt 15 von 16, Rückkehr 8 von 8) |
| S4 | Wettstreit: Familie V2 gewinnt in 3 von 3 | 0,65 | entfällt |
| S5 | Wettstreit: gelaufene Auslösungen beider Formen über 0,95 | 0,70 | entfällt |

## Einordnung

Dass ein einzelnes `>` an der Spiegelstelle schon eine Eingabe kostet, zeigt: Die Befehle im Füllbereich werden ausgeführt und wirken zusammen. Wenn eine Lösung beide Formen tragen soll, muss sie in beiden Lesarten die richtige Rechnung ergeben. Ein Byte nur zu spiegeln reicht dafür nicht. Die erfolgreichen Genotypen aus stufe3_zyklus haben einen anderen Aufbau: `+` an 15 und `>` an 21, gespiegelt dazu `>` an 42 und `+` an 48, und an Stelle 14 ein `a`.

Ein nächster gezielter Eingriff wäre, dieses Muster in B oder V zu übertragen und dann dieselbe Prüfung und denselben Wettstreit durchzuführen. Dafür ist keine Vorhersage geschrieben, und nichts ist gerechnet.
