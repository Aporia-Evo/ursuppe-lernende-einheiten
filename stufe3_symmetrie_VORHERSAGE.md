# stufe3_symmetrie_VORHERSAGE.md

Geschrieben am 28.10.2026 gegen 09:03 Uhr, vor jeder Rechnung dieses Versuchs. Anlass ist ein Review zu stufe3_zyklus. Die Frage lautet: Gewinnt eine V-Variante, deren ergänzendes `>` an beiden Spiegelstellen steht, unter den Bedingungen, unter denen V gegen N verliert? Das wäre ein gezielter Eingriff an der vermuteten Ursache. Gerechnet wird erst nach Freigabe durch den Nutzer.

## Programm

V2 ist V, bei dem zusätzlich Stelle 49 von `a` auf `>` gesetzt ist. Damit steht `>` an Stelle 14 und an Stelle 49. Die Spiegelform von V2, mit umgedrehten Stellen 10 bis 53, trägt `>` ebenfalls an 14 und 49. Gleich V2 ist sie trotzdem nicht, weil der übrige Bereich 10 bis 53 nicht symmetrisch ist. Ein zusätzlicher Befehl kann die bisher richtige Rechnung verändern. Symmetrische Befehle garantieren keine richtige Ausgabe.

Hex V2: 7b5b2e3e7b5d3c5b2d3e2b2b3c5d3e6161617b1b616197ed61467261f92beb6161eb61f96172616161463e071b7b358c2b3e5d3c2b2b3e2d5b3c5d7b3e2e5b7b

## Schritt 1 und 2: Funktionsprüfung (Sekunden, ohne Suppe)

Wie in stufe3_zyklus prüfe ich das Ausgangsgenom V2, das Produkt einer echten Interaktion mit 9 Partnern (Rauschbänder mit den Seeds 1 bis 8 sowie N) und das Rückkehrprodukt (8 frische Rauschpartner, Seeds 101 bis 108). Für jedes wird k auf allen 16 Eingaben bestimmt (2x+1, STEPS 4096). Außerdem halte ich fest, ob der Auslöser unverändert bleibt, und messe selfrep1 von V2 mit 9 Partnerseeds.

Bedingung für Schritt 3: V2 und sein Produkt haben beide k = 16, das Rückkehrprodukt ist V2, der Auslöser bleibt erhalten, und V2 kopiert (selfrep1 ≥ 5 mit Seed 4242).

## Schritt 3: Wettstreit V2 gegen N ohne Punktmutation (nur wenn die Bedingung erfüllt ist)

Der Aufbau ist genau wie D_ohne in stufe3_wettstreit: dieselben Startzustände s21, s22 und s23, dieselben Seeds 31, 32 und 33 und dieselbe zufällige Verteilung der Plätze. Nur V wird durch V2 ersetzt. Die Seeds werden bewusst wiederverwendet. So ist der Vergleich mit D_ohne gepaart, denn Paarung, Prüfreihenfolge und Plätze sind gleich. Es laufen 256 Epochen mit L = 0. Die Klassen nach Identität sind V2, N, Zwilling V2, Zwilling N und sonst, dazu kommt alle 8 Epochen die Funktion. Die Interaktionsmatrix wird wie zuvor erfasst.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| S1 | V2 löst 16 von 16 | 0,50 |
| S2 | V2 kopiert (selfrep1 = 64 mit allen 9 Seeds), und der Auslöser bleibt bei allen 9 Partnern erhalten | 0,70 |
| S3 | Das Produkt von V2 löst 16 von 16, und das Rückkehrprodukt ist V2 | 0,40 |
| S4 | Nur falls Schritt 3 läuft: Die Familie aus V2 und Zwilling ist nach 256 Epochen in 3 von 3 Seeds größer als die Familie aus N und Zwilling | 0,65 |
| S5 | Nur falls Schritt 3 läuft: Die gelaufenen Auslösungen je Genom von V2 und seinem Zwilling liegen beide über 0,95 | 0,70 |

Ist die Bedingung nicht erfüllt, ist das Ergebnis „Der einfache symmetrische Eingriff erhält die Funktion nicht“. Dann folgt kein Wettstreit. Ob eine andere Ergänzung beide Formen funktionsfähig macht, wäre eine eigene Frage, für die ich eine neue Vorhersage schreiben würde.

## Grenzen

Ein einzelner, von Hand gesetzter Eingriff. Ein Sieg von V2 würde zeigen, dass der Nachteil von V in diesem Aufbau an der Spiegelform liegt. Über die Häufigkeit solcher Lösungen in der Suppe sagt er nichts.
