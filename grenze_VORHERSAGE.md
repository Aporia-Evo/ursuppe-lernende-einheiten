# Vorhersage: gepaarter Offline-Lerntest, Schrittgrenze 512 gegen 4096

Geschrieben: 19.10.2026 09:58, vor der Rechnung. Anlass: abgleich_ERGEBNIS.md Fassung 2 und Review vom 19.10.2026.

## Methode
Lernregel wie in lernbarkeit_VORHERSAGE.md: Je Schritt wird ein zufälliges Byte (Position 0 bis 63, Wert 0 bis 255) ersetzt und behalten, wenn die richtigen Bits für 2x über 16 Eingaben nicht sinken. Bei 128 Bits endet das Lernen, wie in der Suppe.
Die Schrittgrenze gilt beim Lernen selbst: Bedingung 512 und Bedingung 4096. Jedes Leben hat in beiden Bedingungen dieselbe Zufallsfolge der Vorschläge (gleicher Seed je Leben). Die angenommenen Änderungen können sich unterscheiden.
Lebenslänge bis S = 10240, Zwischenstand bei S = 40, 160, 640, 2560 und 10240.
Startprogramme:
(A2x) Erbgut der 2x-Nische von Lauf A, Checkpoint 8192, alle 16384 Bänder je 3 Leben = 49152 Leben, Seed 777.
(a) die 5 x + 1-Programme aus dem Langlauf, je 2000 Leben, Seed 12345 wie im ersten Test.
(c) Kontrolle [->+a<], 2000 Leben, Seed 12345 wie im ersten Test.
Gespeichert wird jeder volle 2x-Treffer mit Startprogramm, Leben, Lernschritt und Programm. Jedes Trefferprogramm wird unter beiden Grenzen geprüft, getrennt nach "Ausgabe richtig auf allen 16 Eingaben" und "regulär beendet" (also nicht an der Schrittgrenze abgebrochen).
Benötigte Rate zur Einordnung: Etwa 16 Träger in der Suppe bei rund 1600 neuen Leben je Epoche brauchen 1e-3 je Leben bei einer Haltedauer von 10 Epochen, 1e-4 bei 100 Epochen.
Laufzeit geschätzt 20 bis 60 Minuten.

## Vorhersagen
R0 (Kontrolle): Die Bedingung 512 wiederholt für (a) und (c) bis S = 2560 exakt die alten Trefferzahlen (a: 0, 0, 0, 2; c: 4, 4, 4, 4 von 2000). P = 0,97
E1: Bei (A2x) mit S = 10240 gibt es unter 4096 mehr Treffer als unter 512. P = 0,45
E2: Mindestens ein Trefferprogramm aus Bedingung 4096 hat unter 512 nicht alle 16 Ausgaben richtig (direkter Einfluss der Grenze auf die Messung). P = 0,35
E3: Bei (A2x) mit 4096 und S = 10240 gibt es mindestens 5 Treffer, also mindestens 1e-4 je Leben. P = 0,40
E4: Bei (a) gibt es in beiden Bedingungen mit S = 10240 mehr Treffer als mit S = 2560. P = 0,80
E5: Bei (A2x) gibt es in beiden Bedingungen bis S = 10240 keinen Treffer. P = 0,35

## Lesart (aus dem Review)
Dasselbe Endprogramm besteht nur bei 4096: Die Grenze beeinflusst die Erfolgsmessung.
Lernen mit 4096 findet häufiger Lösungen, die auch bei 512 bestehen: Die Grenze beeinflusst den Suchweg.
Beide ohne Treffer: Die Ursache bleibt bei diesem Umfang offen.
