# stufe3_bremse_VORHERSAGE.md

Geschrieben 23.10.2026 13:15, vor jeder Rechnung. Anlass: Review vom 23.10. zu stufe3_zweig. Die Frage lautet: Findet eine Suche mit gebremster neutraler Drift häufiger verträgliche 2x-Lösungen, oder kommt sie ihnen näher?

## Bewertung des Reviews

Die beiden engeren Formulierungen übernehme ich, sie stehen in stufe3_zweig_ERGEBNIS.md, Fassung 2. Das Design übernehme ich mit einer Ergänzung. Die Kontrolle mit 0 Prozent ist genau Regel B aus stufe3_suche, also Annahme nur bei strikt höheren Bits. Dort nahm B im Median 0 Vorschläge an, erreichte 0 von 2016 Lösungen, und im eingeschränkten Modell kam B zu keiner Lösung. Der Arm ist deshalb billig und als gepaarte Kontrolle sinnvoll, sein Ergebnis ist aber weitgehend bekannt. Außerdem erwarte ich in allen drei Armen 0 Erfolge, wie in suche A bis 16384 Versuche. Die Entscheidung hängt deshalb vermutlich an den Ersatzmaßen. Das steht so auch im Review.

## Methode

Drei Arme mit identischen Bedingungen bis auf eine Regel:
- Grundlage wie stufe3_spur2: Kopierschutz selfrep1 ≥ 5, 504 Genotypen × 4 Leben, Seed 9201, Budget 16384 Versuche.
- Strikte Bitverbesserungen werden immer angenommen, Verschlechterungen nie.
- Neutrale Änderungen (b_ = ps) werden mit der Wahrscheinlichkeit pneu angenommen. Arme: pneu = 1 (Regel A), 0,25 und 0.
- Die Münze für die Neutralannahme kommt aus einem eigenen Zufallsstrom (h3(9301, 2, i)) und wird nur bei b_ = ps gezogen. Die Vorschlagsfolge bleibt daher in allen Armen gleich.
- Abgelehnte Vorschläge zählen zum Budget. Der Münzwurf fällt vor der Kopierprüfung.

Gemessen je Leben:
- Erfolg: ps = 128 bei gültiger Kopie.
- Fortschritt auf dem ursprünglichen Weg wie in stufe3_spur: höchstes f.
- Zähler für angenommene Verbesserungen, angenommene neutrale Änderungen und per Münze abgelehnte neutrale Änderungen.
- Programme und Bits an den 17 Schnappschüssen.
- Zielsuche wie in spur2 (50 Bauformen, D, ndist, nval) an den Schnappschüssen 0, 1024, 4096, 8192 und 16384. Schnappschuss 0 ist in allen Armen gleich und wird einmal gerechnet.

Ort: Hub. Geschätzt etwa 45 Minuten je Arm und 30 Minuten Zielsuche, zusammen etwa 2,5 bis 3 Stunden.

## Maße und Entscheidungsregel

Hauptmaß ist die Zahl der Erfolge je Arm, gepaart über dieselben Leben.

Ersatzmaße, je Arm:
- Annäherung: Anteil der Leben mit D(t) ≤ D(0) − 2 an einem der Schnappschüsse 1024, 4096, 8192, 16384.
- Median über Leben von min_t D(t) − D(0).
- Median von ndist(16384)/ndist(0), Zielerhalt.
- Höchstes f und mittlere Bits am Ende.

Vergleich 0,25 gegen 1, gepaart über Leben. Für Erfolge und Annäherung gilt ein McNemar-Test, für min D ein Vorzeichentest, jeweils zweiseitig mit α = 0,05.

Lesarten, festgelegt nach dem Review:
1. Mehr Erfolge oder signifikant mehr Annäherung bei 0,25, dazu mehr Zielerhalt: Das Bremsen hilft unter diesem Budget.
2. Mehr Zielerhalt bei 0,25, aber nicht mehr Annäherung und keine zusätzlichen Erfolge, dazu signifikant weniger Annäherung oder niedrigere Bits: Die Bremse verhindert auch nötige Übergänge.
3. In allen Armen 0 Erfolge und keiner der Fälle 1 oder 2 eindeutig: nur eine begrenzte Aussage, keine Entscheidung zwischen Weg 1 und Weg 2.
Treffen 2 und 3 zugleich zu, werden beide berichtet.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| B0 | Arm pneu = 1 gibt endb, maxf und snapf aus stufe3_spur identisch wieder | 0,95 |
| B1 | 0 Erfolge in allen drei Armen | 0,85 |
| B2 | Arm 0: Median der angenommenen Änderungen höchstens 1 (in suche B war er 0) | 0,85 |
| B3 | Zielerhalt: Median ndist(16384)/ndist(0) ist bei 0,25 höher als bei 1 und liegt mindestens bei 0,4 | 0,65 |
| B4 | Arm 0: Median ndist(16384)/ndist(0) mindestens 0,9 | 0,75 |
| B5 | Annäherung bei 0,25 nicht häufiger als bei 1 (bei 1 waren es 4,2 Prozent in spur2) | 0,60 |
| B6 | Mittlere Bits am Ende bei 0,25 niedriger als bei 1 | 0,60 |
| B7 | Annäherung in Arm 0 unter 1 Prozent | 0,75 |
| B8 | Lesart 2 oder 3 | 0,75 |

Zu B5 meine Begründung: Auch neutrale Wegschritte werden gebremst. Ein Wegschritt, der die Bits nicht ändert, kommt bei 0,25 nur in einem Viertel der Fälle durch.

## Grenzen

Ein Seed, ein Checkpoint, 50 Bauformen, ein Budget. Bei 0,25 entspricht die Zahl angenommener neutraler Schritte nach 16384 Versuchen grob der von Regel A nach etwa 4096 Versuchen. Ein Teil eines Unterschieds kann deshalb einfach daher kommen, dass die Suche langsamer läuft. Eine längere Laufzeit für den Arm 0,25 wäre ein eigener Nachtrag.
