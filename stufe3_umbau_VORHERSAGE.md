# stufe3_umbau_VORHERSAGE.md

Geschrieben 25.10.2026 08:06, vor jeder Rechnung. Anlass: Review vom 25.10. zu stufe3_nachbarn. Es ist eine begrenzte Prüfung im bestehenden Aufbau, keine neue Versuchsreihe.

## Fragen

1. Funktioniert der umgebaute Kandidat mit `<[->+++<]` an den Stellen 6 bis 14 als vollständiges Programm, also als 3x-Löser auf allen 16 Eingaben, der kopiert?
2. Welche der Zwischenzustände auf dem Weg dorthin erhalten 2x, das Kopieren oder beides?
3. Nebenbei, nach Punkt 2 des Reviews: Wie vielfältig sind die gezogenen 2x-Löser in ihrer Rechen- und Kopierlogik, im Unterschied zur Bytevielfalt?

## Methode

Grundlage sind die 4 Kandidaten aus stufe3_einpflanzen (kandidaten.npz). An den Stellen 6 bis 14 steht bei allen `<[->++<]a`. Umbau: Stelle 12 `<` → `+`, Stelle 13 `]` → `<`, Stelle 14 `a` → `]`. Das Ergebnis ist `<[->+++<]`.

Für alle 8 Teilmengen dieser 3 Änderungen wird gemessen:
- 2x und 3x auf allen 16 Eingaben (full16, 4096 Schritte),
- die Bitwerte für Stufe 2 und Stufe 8 (score_bits16),
- selfrep1 (SK 4242, Schwelle 5).

Die 6 Reihenfolgen werden darauf geprüft, ob alle Zwischenzustände 2x lösen, ob alle kopieren und ob alle beides tun.

Logikvielfalt: Für die 512 gezogenen 2x-Löser nach 512 Epochen aus stufe3_nachbarn werden gezählt:
- verschiedene exakte Byteketten an den Stellen 0 bis 14 (Vorspann und Baustein),
- verschiedene Befehlsklassen-Skelette über alle 64 Stellen. Ein Skelett sind die 10 Befehle einzeln, NUL und eine gemeinsame Klasse für alle übrigen Bytes.

Ort: lokal, Sekunden.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| U0 | Der Umbau löst 3x bei allen 4 Kandidaten | 0,85 |
| U1 | Der Umbau kopiert bei allen 4 Kandidaten | 0,80 |
| U2 | Mindestens ein Zwischenzustand löst 2x (vermutlich nur Stelle 14 allein, ein zusätzliches `]` hinter der Schleife) | 0,60 |
| U3 | Keine Reihenfolge, in der alle Zwischenzustände 2x lösen | 0,80 |
| U4 | Alle 6 echten Zwischenzustände kopieren, bei allen 4 Kandidaten | 0,40 |
| U5 | Höchstens 10 verschiedene Byteketten an den Stellen 0 bis 14 unter den 512 Lösern | 0,60 |
| U6 | Höchstens 32 verschiedene Befehlsklassen-Skelette unter den 512 Lösern | 0,55 |

## Grenzen

Nur dieser eine Umbau an dieser Stelle. Andere 3x-Formen und Wege über mehr als drei Änderungen bleiben ungeprüft. Ob in der Suppe ein Zwischenzustand ohne Kopierfähigkeit mit einem passenden Partner doch vermehrt wird, prüft selfrep1 nicht (Hinweis aus dem Review).
