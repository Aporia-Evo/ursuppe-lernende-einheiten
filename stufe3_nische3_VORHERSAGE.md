# stufe3_nische3_VORHERSAGE.md

Geschrieben 25.10.2026 09:25, vor jeder Rechnung. Freigabe durch den Nutzer am 25.10. Die Frage ist post hoc aus stufe3_umbau entstanden.

## Frage

Wenn sich verträgliche 2x-Kopierer über die 2x-Nische ausbreiten, gelangen Nachfahren dann über Wechselpaare (cnp 0,05) in die 3x-Nische? Entsteht dort ein genetischer 3x-Löser? Und hängt das vom Lernen ab?

Hintergrund aus stufe3_umbau: Vom Kandidaten zu `<[->+++<]` sind es 3 Ersetzungen. Alle Zwischenzustände kopieren, und nach 3x bewertet steigen die Bits auf 4 von 6 Reihenfolgen nicht ab. Ein Lerner in der 3x-Nische könnte deshalb aus Genomen, die schon näher an 3x liegen, leichter einen 3x-Phänotyp machen. Der würde die Dreierprüfung bestehen und das Genom begünstigen. Das wäre derselbe Weg wie bei x+1 in Stufe 2b. Ohne Lernen bleibt nur zufällige Mutation über neutrale Zwischenstufen.

## Methode

Treiber stufe3_nische3.py, abgeleitet von stufe3_einpflanzen.py mit denselben njit-Funktionen aus soup3.py. Parameter wie AF (5 Nischen, side 128, levels 0,1,2,8,9, steps 4096, cnp 0,05, p_succ 1,0, p_base 0,3, select exact). Die 3x-Nische ist Nische 3 (Stufe 8, soup[49152:65536]).

Prüfungen vor den Armen:
- Treiber mit L = 256 gegen soup3.py --resume nach 4 Epochen, byteweise gleich (wie in stufe3_einpflanzen).
- Treiber mit L = 0 gegen soup3.py --resume --learn 0 nach 4 Epochen, byteweise gleich. Der Treiber ruft dann task_step statt task_step_learn auf.

Ablauf je Seed: Neustart aus ck_AF_768, 64 Epochen Einlauf mit L = 256, Zustand speichern. Danach je Arm: Zustand laden, Kandidat k0 aus kandidaten.npz mit 8 Kopien an den Plätzen aus stufe3_einpflanzen einsetzen, 1024 Epochen weiter.

Seeds: 11, 12, 13, 14. Damit liegen sie außerhalb der für die Hauptläufe reservierten Seeds 1 bis 5.

Arme je Seed:
- K256: Kandidat k0, L = 256.
- E256: Elterngenom von k0, L = 256 (Kontrolle).
- K0: Kandidat k0, ab dem Einsetzen L = 0.
Das sind 12 Arme.

Gemessen alle 8 Epochen, für jede der 5 Nischen:
- G_eigen: Genome, die die Aufgabe ihrer Nische auf allen 16 Eingaben ohne Lernen lösen.
- G2x: Genome, die 2x lösen. Das zeigt die Zuwanderung.
- Bestehensquote und Zahl voller Phänotyp-Löser.
In Nische 3 zusätzlich: Kopieranteil unter höchstens 256 G3x-Genomen (selfrep1 ≥ 5) und die Zahl der Genome, die `[->+++<]` enthalten. Schnappschüsse der Nischen 3 und 4 nach 256, 512, 768 und 1024 Epochen. Zurückgehaltene Aufgaben werden nicht gemessen.

Abbruchregel für das Budget: Nach dem ersten Einlauf wird die Zeit gemessen. Ergibt die Hochrechnung für alle 12 Arme mehr als 12 Stunden, entfallen zuerst die K0-Arme der Seeds 13 und 14, dann die von 11 und 12. Das wird als Nachtrag vermerkt.

Ort: Hub.

## Lesarten (Nische 3)

- Entstehen: G3x > 0 an mindestens einem Messpunkt in mindestens 2 von 4 K256-Armen.
- Übernahme: G3x ≥ 1000 nach 1024 Epochen in mindestens 2 von 4 K256-Armen.
- Nein: G3x = 0 an allen Messpunkten in allen 4 K256-Armen.
- Sonst: vereinzelt.
- Lernen nötig: Entstehen bei K256 und in 0 von 4 K0-Armen G3x > 0.
E256 dient als Hintergrund.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| N0 | Beide Gleichheitsprüfungen bestanden | 0,90 |
| N1 | Zuwanderung: G2x in Nische 3 nach 1024 Epochen über 100 in allen 4 K256-Armen | 0,75 |
| N2 | Lesart Entstehen oder Übernahme | 0,30 |
| N3 | Lesart Übernahme | 0,15 |
| N4 | E256: G3x = 0 an allen Messpunkten in allen 4 Armen | 0,90 |
| N5 | K0: G3x > 0 in höchstens 1 von 4 Armen | 0,85 |
| N6 | Nische 4 (2x+1): G_eigen > 0 an mindestens einem Messpunkt in mindestens 2 von 4 K256-Armen | 0,30 |
| N7 | In der 2x-Nische G2x nach 1024 Epochen über 14000 in allen K256-Armen, wie in stufe3_einpflanzen | 0,85 |

Zu N6: Für 2x+1 müssen hinter der Schleife `>+` stehen, das sind etwa 2 Ersetzungen im Füllbereich. Die Prüfung ist nur beschreibend.

## Grenzen

Eine Programmform, ein Checkpoint, 4 Seeds aus derselben Ausgangspopulation, 1024 Epochen. Keine Abstammungsverfolgung: Ein G3x-Genom könnte auch ohne Zuwanderung entstehen. E256 schätzt diesen Hintergrund.
