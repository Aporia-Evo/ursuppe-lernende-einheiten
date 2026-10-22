# stufe3_distanz_VORHERSAGE.md

Geschrieben 22.10.2026 13:45, vor jeder Rechnung. Anlass: stufe3_vertraeglich_ERGEBNIS.md. Verträgliche Programme, die 2x genetisch rechnen und kopieren, gibt es reichlich, der Lerner findet sie aber nicht.

## Literatur vorab

Dass Verdopplungen die Evolvierbarkeit fördern, ist in Avida gezeigt („Gene duplications drive the evolution of complex traits and regulation“, ECAL 2017). Laut Abstract liegt der Nutzen vor allem darin, vorhandene Information zu verdoppeln. Eine eigene Neuheit wäre hier höchstens die Prüfung in der BFF-Suppe mit Lernen. Den Volltext habe ich nicht gelesen.

## Frage

Wie weit sind die Erbgüter der Population von verträglichen Programmen entfernt? Verkürzt eine Verdopplung den Weg? Und gibt es Wege, die der Lerner unter Kopierschutz gehen könnte?

## Daten

512 Erbgüter, zufällig gezogen (Seed 11) aus den 15237 kopierfähigen Erbgütern der 2x-Nische von AF, Epoche 768.

## Verfahren

1. Ziele: Für jedes Erbgut g, jede der 50 Bauformen M, die in Teil 1 des Verträglichkeitstests mindestens einmal erfolgreich waren, und jede Stelle k von 0 bis 64 − Länge(M) entsteht t, also g mit M ab k überschrieben. t ist ein gültiges Ziel, wenn es 2x auf 16 von 16 Eingaben löst und den Selbstkopietest vorwärts besteht (Schwelle 5).
2. d_sub(g): kleinste Zahl geänderter Bytes zwischen g und einem gültigen Ziel. Das ist eine obere Schranke für den Abstand in Ersetzungen.
3. d_dup(g): 1 + kleinste Zahl geänderter Bytes, wenn vorher ein Abschnitt von g der Länge von M an die Stelle k kopiert wird. Gezählt wird nur über gültige Ziele, die Quelle ist jede Stelle s ≠ k. Verglichen wird dann min(d_sub, d_dup).
4. Wege: Für jedes g mit d_sub ≤ 6 wird zum nächsten gültigen Ziel (bei Gleichstand das erste) jede Teilmenge der nötigen Änderungen geprüft, auf Kopierfähigkeit und auf die Bitzahl für 2x. Ein Weg ist für Lerner A mit Kopierschutz gangbar, wenn es eine Reihenfolge gibt, in der jeder Zwischenschritt kopiert und die Bitzahl nie sinkt.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| D0 | Für mindestens 95 Prozent der Erbgüter gibt es ein gültiges Ziel | 0,80 |
| D1 | Median von d_sub zwischen 5 und 8 | 0,60 |
| D2 | Weniger als 5 Prozent der Erbgüter haben d_sub ≤ 2 | 0,80 |
| D3 | Median von min(d_sub, d_dup) ist kleiner als der Median von d_sub | 0,30 |
| D4 | Unter den Erbgütern mit d_sub ≤ 6 hat mindestens jedes zehnte einen gangbaren Weg | 0,35 |

## Lesart

- D1 und D2 erfüllt, D4 verfehlt: Die Lösung liegt weit weg, und der Weg dorthin ist unter Kopierschutz kaum gangbar. Ein neuer Mutationstyp oder eine andere Bewertung wäre dann nötig.
- D4 erfüllt: Es gibt gangbare Wege, sie sind nur selten. Mehr Leben oder eine längere Zeit könnten genügen.
- D3 erfüllt: Verdopplung verkürzt den Weg. Das wäre ein Argument, eine Verdopplungsmutation in die Suppe einzubauen.

## Ort und Aufwand

Hub, 16 Threads, geschätzt 5 bis 20 Minuten.
