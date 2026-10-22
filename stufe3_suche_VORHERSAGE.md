# stufe3_suche_VORHERSAGE.md

Geschrieben 22.10.2026 16:58, vor jeder Rechnung. Anlass: stufe3_nachmessung_ERGEBNIS.md Fassung 2. Der Aufbau folgt den Festlegungen des Nutzers.

## Frage

Scheitert der Lerner mit Kopierschutz an zu wenigen Versuchen oder an der Annahme neutraler Änderungen? Und führen höher bewertete Zwischenstufen tatsächlich weiter zur Lösung?

## Teil 1: echter Lerner, Budget × Annahmeregel

- Startprogramme: die 504 Erbgüter mit gültigem Ziel aus stufe3_distanz, je 4 Leben. Das sind 2016 Leben je Regel.
- Gepaarte Zufallsfolgen: Leben i hat in beiden Regeln dieselbe Folge von Vorschlägen, aus h3(9201, 1, i).
- Regel A: richtige Bits, nicht schlechter, neutrale Änderungen werden angenommen.
- Regel B: richtige Bits, nur echte Verbesserung.
- Beide Regeln mit Kopierschutz: Ein Kandidat, der angenommen würde, muss den Selbstkopietest vorwärts bestehen (Schwelle 5).
- Vorschläge an allen 64 Stellen, wie im echten Lerner.
- Budget: Ein Lauf mit 16384 Versuchen. Festgehalten wird, nach wie vielen Versuchen die Lösung erreicht war. Daraus folgen die Erfolge für die Budgets 256, 1024, 4096 und 16384, denn der Lerner hält bei Erfolg an, und die Folge der Vorschläge ist für jedes Budget dieselbe.
- Erfolg: 2x auf 16 von 16 Eingaben. Am Endprogramm wird nachgeprüft: 2x, Kopieren vorwärts und rückwärts.

Hauptkennzahl: Anteil erfolgreicher Leben je Regel und Budget, mit Jeffreys-Intervall. Dazu der gepaarte exakte McNemar-Test zwischen A und B je Budget, zweiseitig. Mittlere Suchzeiten werden nur zusätzlich berichtet, denn erfolglose Läufe gingen darin unter.

## Teil 2: eingeschränktes Modell auf den gefundenen Wegen

Ausdrücklich ein eingeschränktes Modell: Es zählen nur Änderungen innerhalb des Weges vom Erbgut zum nächsten verträglichen Ziel. Der echte Lerner kann diese Wege verlassen. Daten aus stufe3_nachmessung und stufe3_tritt.

- Hilfreiche Verbesserungen: Für jeden erreichbaren Zustand vor der Lösung mit höherem Bitwert als der Start wird geprüft, ob von ihm aus nach derselben Regel noch ein zulässiger Weg zu einer Lösung führt. Das wird für Regel A und Regel B getrennt berechnet.
- Erreichbarkeit unter Regel B, also nur mit echten Verbesserungen, als Vergleich zu den 326 Fällen unter Regel A.
- Dreierprüfung: Für jede Zwischenstufe die Zahl k der vollständig richtigen Eingaben für 2x und die Wahrscheinlichkeit C(k,3)/C(16,3), die Dreierprüfung zu bestehen.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| S1 | Regel A erreicht mit 16384 Versuchen höchstens 1 Prozent Erfolg | 0,75 |
| S2 | Regel B hat mit 16384 Versuchen mehr Erfolge als Regel A | 0,50 |
| S3 | Für mindestens eine Regel gibt es mit 16384 mehr Erfolge als mit 4096 Versuchen | 0,60 |
| S4 | Unter Regel A liegt mindestens die Hälfte der höher bewerteten erreichbaren Zustände noch auf einem zulässigen Weg zur Lösung (eingeschränktes Modell) | 0,55 |
| S5 | Unter Regel B ist die Lösung für weniger Erbgüter erreichbar als die 326 unter Regel A (eingeschränktes Modell) | 0,80 |
| S6 | Die Startprogramme bestehen die Dreierprüfung für 2x im Median mit weniger als 0,01 | 0,85 |

## Lesart

- S1 erfüllt und S3 verfehlt: Mehr Versuche helfen kaum. Dann liegt es eher an der Suchdynamik als am Budget.
- S2 erfüllt: Die neutrale Annahme schadet hier. Die Regel wäre ein Hebel, bei Stufe 2b und dem Schritt zu 2x vom Kopierer aus aber gegen ihren dort gezeigten Nutzen abzuwägen.
- S4 verfehlt: Viele Verbesserungen führen in Sackgassen. Dann leitet die Bitbewertung auf diesen Wegen oft falsch.

## Ort und Aufwand

Hub, 16 Threads. Grob geschätzt 1,5 bis 3 Stunden, der Kopierschutz ist der teure Teil.
