# Trittstein-Suche nach dem Pilot (post hoc, offengelegt)

Grundlage: Langlauf ohne Lernen, Checkpoint Epoche 20480, Nische x + 1 (15.166 voll richtige Bänder, 3.777 verschiedene Programme).

1. Ein-Byte-Nachbarschaft der 20 häufigsten vollständigen x + 1-Lösungen (je 64 x 256 Mutanten): Voll erreichbar sind nur Ziele mit Steigung 1, nämlich x + 1, x + (x > 0), max(x, 1), 1, x, 0, x + 2 (259 Mutanten) und 2 (6 Mutanten). Für 2x, 2x + 1, 2x - 1 und 3x + 1 erreicht keine Mutante mehr als 2 von 16.
2. Richtige Bits bei 2x: Die Lösungen haben 89 von 128, etwa 1.650 bis 2.140 Mutanten je Programm verbessern das, höchstens bis 98. Eine abgestufte Selektion hätte also eine lokale Richtung.
3. Aufgabe "x verschieben" (Ausgabe x, Eingabe danach 0): [->+<] löst sie auf 16 von 16, }. auf 1 von 16. [->++<] (2x) ist eine Mutation von [->+<] entfernt.
4. Beobachtung nebenbei: Die zweithäufigste Lösung ist die erste rückwärts gelesen. Der Kopierer schreibt umgekehrte Kopien.

Folgerung: Zwischenstufen mit Steigung 1 (x + 2, x + 3) führen nicht über das Tal. Ein Trittstein, der Schleifen erzwingt, könnte es. Daraus folgt der Trittstein-Lauf (trittstein_VORHERSAGE.md).

Nachtrag 19.10.2026 (Korrektur): Punkt 3 ist falsch gezählt. [->++<] ist von [->+<] nur mit Einfügen eine Mutation entfernt. BFF mutiert durch Ersetzen, so gezählt sind es drei Ersetzungen (siehe tal_ERGEBNIS.md). Außerdem löst die Suppe das Verschieben ohne Schleife, indem sie eine Null über die Eingabe kopiert (siehe trittstein_ERGEBNIS.md).
