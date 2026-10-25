# stufe3_nachbarn_VORHERSAGE.md

Geschrieben 25.10.2026 07:54, vor jeder Rechnung. Schritt 1 nach dem Einpflanzungstest, Freigabe durch den Nutzer am 25.10.

Frage: Liegen unter den genetischen 2x-Lösern, die sich nach dem Einsetzen über die Nische ausgebreitet und verändert haben, Programme, die einen einzigen Ersetzungsschritt von einem kopierfähigen 3x-Löser entfernt sind? Und werden das mit der Zeit mehr als bei den eingesetzten Kandidaten?

Einordnung: Das prüft die Idee neutraler Netze in diesem Aufbau (Wagner 2008, Draghi et al. 2010). Ein solcher Nachbar zeigt nur, dass 3x in einem Schritt erreichbar wäre. Ob er in der Suppe entsteht und sich durchsetzt, prüft erst Schritt 2.

## Daten und Methode

Grundlage sind die Nischen-Schnappschüsse der 8 Kandidatenläufe der Hauptbedingung aus stufe3_einpflanzen (8 Kopien, Kandidaten k0 bis k3, Seeds 1 und 2), jeweils nach 64, 128, 256 und 512 Epochen. Als Vergleich zur Zeit 0 dienen die 4 eingesetzten Kandidaten. Es gibt keinen neuen Suppenlauf.

- Stichprobe: Je Lauf und Zeitpunkt werden 64 genetische 2x-Löser gezogen (volle 16 Eingaben, Stufe 2, 4096 Schritte), mit np.random.default_rng(2510 + Laufnummer · 10 + Zeitindex). Gibt es weniger als 64, werden alle genommen. Insgesamt sind es höchstens 2048 Programme und die 4 Kandidaten.
- Je Programm werden alle 64 · 255 = 16320 Einzelersetzungen geprüft:
  - n3: Zahl der Nachbarn, die 3x (Stufe 8) auf allen 16 Eingaben lösen.
  - n3k: davon die, die kopieren (selfrep1 ≥ 5, SK 4242, wie in stufe3_distanz).
  - n2: Zahl der Nachbarn, die weiter 2x auf allen 16 Eingaben lösen. Das misst die Robustheit, ohne Kopierprüfung, weil diese für Tausende Nachbarn zu teuer wäre.
- Zusätzlich wird die Zahl verschiedener Genome in jeder Stichprobe gezählt.
- Für jeden gefundenen kopierfähigen 3x-Nachbarn werden das Ausgangsprogramm, die Stelle und der neue Wert gespeichert.

Zurückgehaltene Aufgaben (3x+1, 4x+1, 5x+3) werden nicht gemessen. 3x ist eine Trainingsnische (Stufe 8 in AF).

Ort: Hub, wo die Schnappschüsse liegen. Geschätzt einige Minuten.

## Lesart

- Ja: Nach 512 Epochen haben, über alle 8 Läufe zusammen, mindestens 1 Prozent der gezogenen 2x-Löser mindestens einen kopierfähigen 3x-Nachbarn, und es sind mehr als bei den Kandidaten zur Zeit 0.
- Nein: Zu keinem Zeitpunkt wird ein kopierfähiger 3x-Nachbar gefunden.
- Selten: alles dazwischen.

Schritt 2 (Einpflanzen mit Messung der 3x-Nische) ist nur bei Ja oder Selten sinnvoll.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| F0 | Die 4 Kandidaten zur Zeit 0 haben keinen kopierfähigen 3x-Nachbarn, n3k = 0 | 0,90 |
| F1 | Lesart Ja | 0,30 |
| F2 | Lesart Nein | 0,40 |
| F3 | Der Median von n2 nach 512 Epochen ist mindestens so groß wie der Median der 4 Kandidaten | 0,55 |
| F4 | Nach 512 Epochen enthält die Stichprobe im Median über die Läufe mindestens 32 verschiedene Genome | 0,60 |
| F5 | Falls 3x-Nachbarn gefunden werden, liegt die geänderte Stelle in mindestens der Hälfte der Fälle im Bausteinbereich, also an den Stellen 6 bis 16 | 0,60 |

Begründung zu F0: Bei den Kandidaten folgt `aaaa` direkt auf `<[->++<]`. Für `<[->+++<]` braucht es etwa drei Ersetzungen.

## Hinweis zu den Seeds, Nachtrag vor der Rechnung

Im Einpflanzungstest habe ich die Seeds 1 und 2 als Fortsetzungsseeds verwendet. Laut Projektnotiz sind die Seeds 1 bis 5 für die späteren Hauptläufe von Stufe 3 reserviert. Die Läufe starteten aber aus den Genomen von AF 768 (Seed 101), sie geben deshalb keinen Zustand eines Hauptlaufs wieder. Gemessen wurde nur die 2x-Nische, keine zurückgehaltene Aufgabe. Ich halte das für unschädlich, vermerke es aber im Einpflanzungsbericht beim nächsten Stand.

## Grenzen

Praktisch eine Programmform aus einem Checkpoint, 2 Seeds. Erfasst sind nur Einzelersetzungen, Einfügungen und Löschungen nicht. Die Robustheit wird ohne Kopierprüfung gemessen.
