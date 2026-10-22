# Vorhersage: Das besonders lernbare Programm aus dem Umkehrtest (Offline)

Geschrieben: 19.10.2026 21:56, vor der Rechnung. Anlass: umkehr_ERGEBNIS.md und Review vom 19.10.2026, vom Nutzer freigegeben.

## Programme
P1 und P2: die beiden g-Ziehungen 288 und 201 aus umkehr_roh.npz, mit gleicher Befehlsfolge, sie unterscheiden sich in einem Füllbyte (Klasse Rest, 97 von 128 Bits für 2x). R(P1) und R(P2): umgedreht.
Bisher bekannt: P1 12 von 200 Leben, P2 10 von 200, beide umgedreht 0 von 200.

## Messung
Je Programm 5000 Leben mit frischer Arbeitskopie und neuen, unabhängigen Seeds (nicht die aus dem Umkehrtest), Lernregel wie bisher, 2560 Lernversuche, 4096 Ausführungsschritte. Gespeichert werden der Treffer, der Lernschritt des Treffers und die gelernte Lösung.
Für jede Lösung wird eine minimale Änderungsmenge bestimmt: Geänderte Bytes werden der Reihe nach von links auf den Startwert zurückgesetzt, wenn die Lösung danach noch 2x auf allen 16 Eingaben löst. Das Ergebnis hängt von dieser Reihenfolge ab und ist eine minimale, nicht unbedingt die kleinste Menge.

## Vorhersagen
O1: P1 und P2 lernen 2x jeweils in 3 % bis 9 % der Leben. P = 0,75
O2: R(P1) und R(P2) lernen 2x jeweils in weniger als 0,5 % der Leben. P = 0,80
O3: Mindestens 50 % der Lösungen von P1 haben dieselbe minimale Änderungsmenge (gleiche Positionen und Werte). P = 0,40
O4: Mindestens 80 % der minimalen Änderungsmengen von P1 umfassen höchstens 3 Bytes. P = 0,50
