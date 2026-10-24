# stufe3_engpass_ABSCHLUSS.md

Geschrieben 24.10.2026 07:57. Abschluss der Versuchsreihe zum Engpass bei 2x, 21. bis 24.10.2026. Die Reihe endet an der mit dem Review vereinbarten Entscheidungsgrenze.

## Befund

Im untersuchten Aufbau gibt es verträgliche Lösungen, und es gibt zulässige Übergänge zu ihnen. Der geschützte Lerner findet unter den getesteten Budgets trotzdem keine Lösung. Eine seltenere Annahme neutraler Änderungen verbessert einige Hilfskennzahlen, ein Vorteil beim Finden von Lösungen ist aber nicht nachgewiesen. Null Erfolge in allen Armen beweisen nicht, dass die Erfolgswahrscheinlichkeiten gleich sind.

## Belege in Kurzform

1. Verträgliche 2x-Lösungen existieren: 2170 von 9132 konstruierten Programmen lösen 2x und kopieren (stufe3_vertraeglich). 504 von 512 Genotypen haben ein verträgliches Ziel, mit einem Median von 7 Substitutionen (stufe3_distanz).
2. Zulässige Übergänge existieren: Unter Regel A mit Kopierschutz ist das Ziel im eingeschränkten Modell für 326 von 504 Genotypen erreichbar (stufe3_nachmessung).
3. Ohne Kopierschutz findet der Lerner 2x-Lösungen, die nicht kopieren. Mit Kopierschutz findet er keine (stufe3_vertraeglich, stufe3_suche: 0 von 2016 bis 16384 Versuche, für Regel A und B).
4. Die nötigen Wegschritte werden vorgeschlagen, im Median 7 je Leben, aber zu 92 Prozent abgelehnt, meist weil die Bits sinken (stufe3_spur2).
5. Die Zahl verträglicher Zielprogramme fällt in den ersten 1024 Versuchen im Median von 738 auf rund 100. Die erste Verbesserung verursacht das nicht. Der Verlust entsteht im weiteren Suchprozess, auch durch neutrale Änderungen (stufe3_zweig).
6. Eine Bremse auf 25 Prozent Neutralannahme erhält etwas mehr Ziele, bringt aber keine zusätzliche Annäherung und keine Lösung. Gleichzeitig blockiert sie neutrale Wegschritte (stufe3_bremse).

## Korrekturen in der Reihe

- stufe3_tritt Fassung 2: drei falsche Aussagen aus Fassung 1.
- stufe3_spur: Ich hatte die Ursache in der Seltenheit der Vorschläge vermutet. Tatsächlich liegt sie in der Ablehnung (spur2).
- stufe3_spur2 und stufe3_zweig, je Fassung 2: engere Deutung.
- stufe3_bremse Fassung 2: Zeitpunkte der Annäherungszahl ausgewiesen (Abgleich 85 gegen 30).

## Was offen bleibt

Die größere Forschungsfrage ist nicht beantwortet: Wie können lernende Einheiten 2x genetisch übernehmen und dabei weiter kopieren? Weg 1, eine veränderte Prüfumgebung, wäre eine neue Versuchsreihe mit eigener Vorhersagedatei und eigener Erfolgsschwelle. Dass er Weg 2 überlegen ist, zeigen diese Ergebnisse nicht. Für alle Befunde gilt: ein Seed, ein Checkpoint (AF 768), 50 Bauformen.
