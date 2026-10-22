# stufe3_spur_VORHERSAGE.md

Geschrieben 23.10.2026 00:22, vor jeder Rechnung und bevor weitere Daten angesehen werden. Anlass: stufe3_suche_ERGEBNIS.md. Der Lerner mit Kopierschutz findet die verträgliche 2x-Lösung nie, obwohl im eingeschränkten Modell Wege existieren. Offen ist, ob der Zugang selten ist, ob er lange verweilt oder ob er abwandert.

## Aufbau

- Dieselben 2016 Leben wie Regel A in stufe3_suche: 504 Startprogramme, je 4 Leben, Zufallsfolge h3(9201, 1, i), Regel „richtige Bits, nicht schlechter“, Kopierschutz vorwärts mit Schwelle 5, 16384 Versuche. Die Läufe sind damit Wiederholungen und werden zusätzlich mitgeschrieben.
- Weg: Für jedes Startprogramm sind die d Stellen, an denen es sich vom nächsten verträglichen Ziel aus stufe3_distanz unterscheidet, mit den Zielwerten bekannt. Meist ist d = 7.

## Kennzahlen je Leben

- Fortschritt f(t): Zahl der Wegstellen, an denen die Arbeitskopie den Zielwert trägt, von 0 bis d.
- Drift o(t): Zahl der Stellen außerhalb des Weges, die vom Start abweichen.
- Höchster Fortschritt, Zeitpunkt seines ersten Erreichens, Zahl der Anstiege und Rückgänge von f.
- Versuche mit f ≥ d − 1, das heißt Verweilen eine Änderung vor dem Ziel.
- Probe beim ersten Erreichen von f = d − 1: Die fehlende Wegstelle wird auf den Zielwert gesetzt, und es wird geprüft, ob das Programm dann 2x löst und kopiert. Das trennt Verweilen von Abwandern durch Drift.
- Schnappschüsse von f und o alle 1024 Versuche.

Kontrolle: Erfolge und Endbitwerte müssen mit stufe3_suche Regel A übereinstimmen.

## Lesart, vorher festgelegt

- Seltener Zugang: Der Median des höchsten Fortschritts liegt höchstens bei d/2, und weniger als 5 Prozent der Leben erreichen f ≥ d − 1.
- Verweilen: Viele Leben erreichen f = d − 1, die Probe gelingt meist, aber der letzte Schritt kommt in den verbleibenden Versuchen nicht.
- Abwandern: Viele Leben erreichen hohe Fortschritte, aber f sinkt danach wieder, oder die Probe misslingt, weil die Drift außerhalb des Weges den Abschluss verdirbt.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| R0 | Kontrolle: 0 Erfolge und Endbitwerte gleich wie in stufe3_suche Regel A | 0,95 |
| R1 | Median des höchsten Fortschritts höchstens 3 | 0,60 |
| R2 | Weniger als 5 Prozent der Leben erreichen f ≥ d − 1 | 0,70 |
| R3 | Unter den Leben, die f = d − 1 erreichen, gelingt die Probe bei weniger als der Hälfte | 0,50 |
| R4 | Median der Zahl der Rückgänge von f je Leben mindestens 1 | 0,70 |
| R5 | Median der Drift am Ende mindestens 20 Stellen | 0,60 |

## Ort und Aufwand

Hub, 16 Threads, etwa 45 bis 60 Minuten, wie Regel A in stufe3_suche.
