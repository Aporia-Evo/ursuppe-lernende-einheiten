# stufe3_spur2_ERGEBNIS.md

Korrekturhinweis, Fassung 2 vom 23.10.2026 10:38: Nach dem Review vom 23.10. ist die Deutung enger gefasst. Geändert sind Kurzfassung Punkt 3, Deutung Punkt 2 und 3 und ein Satz in den Grenzen. Fassung 1 bleibt als frühere Version des Artefakts erhalten. Zahlen und Vorhersagetabelle sind unverändert.

Geschrieben 23.10.2026 09:37. Vorhersage: stufe3_spur2_VORHERSAGE.md (23.10.2026 08:03). Gerechnet auf dem Hub mit 16 Threads: Teil A 45 Minuten, insgesamt 85 Minuten. Rohdaten in ursuppe_2b\stufe3_spur2_lauf\spur2_out\spur2.npz, Auswertung mit stufe3_spur2_auswertung.py nach stufe3_spur2_auswertung.json.

## Kurzfassung

1. Die nötigen Wegschritte werden vorgeschlagen, im Median 7 je Leben, aber zu 92 Prozent abgelehnt. Häufiger, weil die Bits sinken (8643), als wegen des Kopierschutzes (5066).
2. Anderen Zielen der Bauformenfamilie nähert sich der Lerner selten. Nur 85 von 2016 Leben (4,2 Prozent) kommen irgendeinem Ziel um mindestens 2 Stellen näher als am Start. Die Annäherung hält meist nur einen Schnappschuss.
3. Unerwartet war: Schon nach 1024 Versuchen fällt die Zahl gültiger Konstruktionen im Median von 738 auf 112. Etwa 17 Prozent der Zustände haben unter den 50 Bauformen gar keine gültige Konstruktion mehr.

## Prüfungen

- Teil A gibt alle 12 Felder aus spur.npz identisch wieder.
- Der Startabstand stimmt für alle 2016 Leben mit stufe3_distanz überein.
- Die angenommenen Wegvorschläge stimmen mit ninc überein.
- Alle 34272 Zustände kopieren (selfrep1 ≥ 5).
- 0 Erfolge, wie in stufe3_spur.

## Zahlen

Wegvorschläge je Leben: Quartile 0, 5, 7, 9, 20. Insgesamt 14928, davon 8643 wegen sinkender Bits und 5066 wegen des Kopierschutzes abgelehnt, also 91,8 Prozent. Im Median je Leben werden alle Wegvorschläge abgelehnt.

Annäherung nach der Entscheidungsregel (D(t) ≤ D(0) − 2 und D(t) < h_orig(t), t ≥ 1): 85 Leben, 4,2 Prozent. Die längste zusammenhängende Folge betrug bei 56 dieser Leben 1 Schnappschuss, bei 11 Leben 2, bei 10 Leben 3, und 8 Leben lagen darüber. Mit der Schwelle D(0) − 1 waren es 419 Leben, 20,8 Prozent, davon 257 nur für einen Schnappschuss. Die wörtliche Fassung, die eine ungültige ursprüngliche Konstruktion mitzählt, ergibt fast dasselbe (85 und 416).

Kleinster Abstand über die Schnappschüsse 1 bis 16 minus D(0): −3: 2, −2: 83, −1: 339, 0: 1248, 1: 333, 2: 11.

Abstand am Ende minus D(0): −2: 6, −1: 76, 0: 807, 1: 762, 2: 26, kein Ziel: 339. Der Median ist +1 mit den Leben ohne Ziel und 0 ohne sie.

Zielwechsel am Ende in 56,6 Prozent der Leben. Die ursprüngliche Konstruktion ist am Ende in 70,4 Prozent ungültig. Der Anteil mit Zielwechsel steigt von 0,31 nach 1024 Versuchen auf 0,57.

Gültige Konstruktionen, Median über die Zeit: 738, 112, 92, 81, 80 und danach etwa 80 bis 92. Verschiedene Zielprogramme verlaufen fast gleich (738, 102, 90, 80, …). Ziele im Mindestabstand: durchgehend Median 4. Das Verhältnis nval(Ende)/nval(0) hat den Median 0,16.

Befehlsklassen-Drift außerhalb des Weges: am Ende Median 8, die Byte-Drift liegt zum Vergleich bei 49. Im Mittel sind es 4,8 nach 1024 Versuchen und 7,7 am Ende.

Ausgaben: Der Ausgabevektor weicht am Ende in 62,5 Prozent der Leben vom Start ab, nach 1024 Versuchen schon in 46 Prozent. Die Bits liegen am Ende bei 1260 Leben höher und bei 756 gleich, bei keinem niedriger. Im Mittel steigen sie von 89,2 auf 96,5 nach 1024 Versuchen und auf 97,0 am Ende.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| Q0 | Wiederholung identisch | 0,95 | erfüllt |
| Q1 | Median Wegvorschläge zwischen 4 und 10 | 0,75 | erfüllt, 7 |
| Q2 | mindestens 80 Prozent abgelehnt | 0,70 | erfüllt, 91,8 Prozent |
| Q3 | Bits überwiegen den Kopierschutz | 0,60 | erfüllt, 8643 gegen 5066 |
| Q4 | Lesart nein oder selten | 0,75 | erfüllt, selten (4,2 Prozent) |
| Q5 | Median min D − D(0) ist 0 | 0,60 | erfüllt |
| Q6 | Median D(Ende) − D(0) mindestens 0 | 0,75 | erfüllt, +1 |
| Q7 | Zielwechsel am Ende mindestens 30 Prozent | 0,50 | erfüllt, 56,6 Prozent |
| Q8 | nval(Ende)/nval(0) zwischen 0,5 und 1,5 | 0,60 | verfehlt, 0,16 |
| Q9 | Befehlsklassen-Drift höchstens 5 | 0,65 | verfehlt, 8 |
| Q10 | Ausgaben am Ende geändert in mindestens 50 Prozent | 0,55 | erfüllt, 62,5 Prozent |
| Q11 | alle Zustände kopieren | 0,95 | erfüllt |

## Nachauswertung, post hoc

Nach Ansicht der Zahlen gerechnet, nicht vorab festgelegt:
- Ohne Ziel sind nach 1024 Versuchen 16,9 Prozent der Zustände, danach schwankt der Anteil zwischen 15 und 18 Prozent. 1216 Leben sind irgendwann ohne Ziel, 877 davon haben am Ende wieder eines. Am Ende sind 339 Leben aus 244 Genotypen ohne Ziel.
- Der Verlust an Zielen hängt mit dem Bitgewinn zusammen. Wo die Bits in den ersten 1024 Versuchen gleich blieben (1086 Leben), sinkt nval im Median auf das 0,875fache. Wo sie stiegen (930 Leben), sinkt es auf das 0,21fache. Leben ohne Ziel am Ende haben im Median 15 Bits gewonnen, Leben mit Ziel 2.

## Deutung, vorläufig

1. Für die erfassten Wegvorschläge ist die Ablehnung der Engpass, nicht die Seltenheit der Vorschläge. Von 14928 Wegvorschlägen wurden 1219 angenommen, im Mittel 0,60 je Leben. Das korrigiert die Ursache, die ich in stufe3_spur nahegelegt hatte. Ein ursprüngliches Zielbyte ist im veränderten Programm aber nicht automatisch ein hilfreicher Schritt. Seine Ablehnung kann unter der aktuellen Bewertung richtig sein. Gemessen ist zunächst nur die Unverträglichkeit mit dem früheren Weg.
2. Höhere Bitwerte gehen in diesen Läufen häufig mit weniger verträglichen Konstruktionen aus der untersuchten Bauformenfamilie einher. Das ist eine Korrelation in einem Seed. Ob einzelne Verbesserungen die Ziele zerstören, ist nicht gezeigt.
3. Von einer Sackgasse im allgemeinen Sinn kann ich nicht sprechen. Keine gültige Konstruktion unter 50 Bauformen schließt andere Lösungen oder mehrstufige Umbauten nicht aus. Die Zahl gültiger Konstruktionen ist auch keine Erreichbarkeitswahrscheinlichkeit. Die Zahl verschiedener Zielprogramme verläuft fast gleich (Median 738, 102, 90, 80 …), doppelte Konstruktionen erklären den Rückgang also nicht.
4. Zum Befund aus stufe3_suche, dass 90 Prozent der höher bewerteten Zustände auf einem Lösungsweg bleiben, besteht kein Widerspruch. Dort ging es um den eingeschränkten Raum zwischen Start und gewähltem Ziel. Der echte Lerner verändert zusätzlich viele andere Stellen.
5. Prüfbare Hypothese für den nächsten Schritt: Die Bitbewertung bevorzugt Zwischenleistungen, die mit den verträglichen Bausteinen nicht zusammenpassen. Weg 2 bleibt damit offen.

## Grenzen

- Ein Seed, ein Checkpoint, nur die 50 Bauformen. „Kein Ziel“ heißt nur, dass keine dieser 50 Bauformen ein Ziel liefert. D(t) ist eine obere Schranke.
- 17 Zeitpunkte je Leben, kurze Annäherungen dazwischen sind unsichtbar.
- Der Zusammenhang zwischen Bitgewinn und Zielverlust ist post hoc und korrelativ. Ein Vergleich nur mit neutralen Änderungen könnte den Erhalt der Ziele prüfen, aber keine Lösungserfolge vergleichen, denn ohne Bitgewinn erreicht ein Start unter 128 Bits nie eine Lösung.
