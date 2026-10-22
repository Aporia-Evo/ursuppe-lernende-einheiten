# stufe3_suche_ERGEBNIS.md

Geschrieben 22.10.2026 17:47. Vorhersage: stufe3_suche_VORHERSAGE.md. Teil 1 lief auf dem Hub mit 16 Threads (Regel A 44 Minuten, Regel B 16 Sekunden), Teil 2 lokal aus den Daten der Nachmessung. Rohdaten in ursuppe_2b\stufe3_suche_lauf\suche_out.

## Ergebnis in drei Sätzen

Der echte Lerner mit Kopierschutz erreicht in 2016 Leben je Regel keine einzige verträgliche 2x-Lösung, auch nicht mit 16384 Versuchen. Mehr Budget hilft hier also nicht erkennbar, und die obere Grenze des Erfolgsanteils liegt bei etwa 0,12 Prozent. Im eingeschränkten Modell sind neutrale Schritte notwendig, und höher bewertete Zustände liegen meist noch auf einem Weg zur Lösung. Das Scheitern ist damit eher eine Frage der Suchdynamik als eine Frage von Sackgassen.

## Teil 1: echter Lerner

| Regel | Erfolge bei 256 / 1024 / 4096 / 16384 Versuchen | obere Jeffreys-Grenze bei 16384 | Annahmen je Leben (Median) | Kopier-Vetos je Leben (Median) | Leben mit höherem Endbitwert | Bitgewinn Median, Maximum |
|---|---|---|---|---|---|---|
| A, neutral erlaubt | 0 / 0 / 0 / 0 von 2016 | 0.12 % | 13089 | 2571 | 62.5 % | 3, 56 |
| B, nur Verbesserung | 0 / 0 / 0 / 0 von 2016 | 0.12 % | 0 | 0 | 44.1 % | 0, 56 |

Der McNemar-Test zwischen A und B entfällt, denn es gibt keine Erfolge. Mittlere Suchzeiten sind nicht bestimmbar. Bitwert der Startprogramme im Median 96 von 128. Unter Regel B wird im Median keine einzige Änderung angenommen.

## Teil 2: eingeschränktes Modell auf den gefundenen Wegen

Ausdrücklich ein eingeschränktes Modell: Es zählen nur Änderungen innerhalb des Weges zum nächsten verträglichen Ziel, in aufsteigender Richtung. Der echte Lerner kann diese Wege verlassen.

- Regel A: Lösung erreichbar bei 326 von 504 Erbgütern. Unter den 23954 erreichbaren Zuständen vor der Lösung mit höherem Bitwert als der Start liegen 90 Prozent noch auf einem zulässigen Weg zur Lösung, im Median je Erbgut 91 Prozent.
- Regel B: Lösung erreichbar bei 0 Erbgütern. Von den 1434 höher bewerteten erreichbaren Zuständen führt keiner weiter zur Lösung.
- Dreierprüfung: Die Startprogramme haben 1 oder 2 vollständig richtige Eingaben für 2x (1 bei 321, 2 bei 183). Die Chance, die Dreierprüfung zu bestehen, ist damit 0. Keine kopierfähige Zwischenstufe vor der Lösung hat mehr als 3 richtige Eingaben. Das ergibt höchstens 1/560, also etwa 0,0018.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| S1 | A höchstens 1 Prozent Erfolg bei 16384 | 0,75 | erfüllt, 0 von 2016 |
| S2 | B mehr Erfolge als A bei 16384 | 0,50 | verfehlt, 0 gegen 0 |
| S3 | mehr Erfolge bei 16384 als bei 4096 für eine Regel | 0,60 | verfehlt, überall 0 |
| S4 | unter A mindestens die Hälfte der höher bewerteten erreichbaren Zustände auf einem Weg zur Lösung (Modell) | 0,55 | erfüllt, 90 Prozent |
| S5 | unter B weniger Erbgüter mit erreichbarer Lösung als 326 (Modell) | 0,80 | erfüllt, 0 |
| S6 | Startprogramme bestehen die Dreierprüfung im Median mit weniger als 0,01 | 0,85 | erfüllt, 0 |

## Deutung, vorläufig

1. Neutrale Schritte sind auf diesen Wegen notwendig, denn ohne sie ist im Modell keine Lösung erreichbar. Der echte Lerner mit neutralen Schritten kommt aber trotzdem nie an. Er nimmt im Median 13089 von 16384 Vorschlägen an und driftet entsprechend stark. Neutrale Drift kann also beides sein: notwendiger Übergang und Ursache dafür, dass der Weg verloren geht. Getrennt ist das hier nicht.
2. Sackgassen erklären das Scheitern im Modell nicht. 90 Prozent der höher bewerteten Zustände führen noch weiter. Wie oft der echte Lerner solche Zustände überhaupt besucht, ist nicht gemessen.
3. Bei 62,5 Prozent der Leben steigt der Bitwert unter A, im Median um 3 Bit. Der Lerner findet also Verbesserungen, aber keine, die bis zur Lösung führen.
4. Auf Ebene der Population sind die Zwischenstufen kaum begünstigt. Sie bestehen die Dreierprüfung höchstens mit etwa 0,2 Prozent Chance.
5. Ein Wechsel zu Weg 1 ist durch diese Ergebnisse nicht begründet. Offen ist vor allem, ob der Lerner seltenen Zugang hat, lange verweilt oder abwandert. Das soll eine Spurmessung klären.

## Grenzen

Ein Seed, ein Checkpoint, 504 Startprogramme mit je 4 Leben. Ohne Erfolge ist der Vergleich der Regeln nicht trennscharf. Teil 2 ist ein eingeschränktes Modell. Der Kopierschutz prüft nur vorwärts mit Schwelle 5.
