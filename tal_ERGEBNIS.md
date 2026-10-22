# Ergebnis: Breite des Tals zu 2x (post hoc zum Pilot)

Vorhersage: tal_VORHERSAGE.md (19.10.2026, 0:39, Nachtrag vor dem Dreifach-Scan). Gerechnet am 19.10.2026 bis 00:50.
Ersetzungen mit 11 Werten je Position (10 BFF-Befehle und Füllbyte), 64 Positionen, 512 Schritte, Eingaben 0 bis 15.

## Positivkontrollen
[->+a<] gibt x aus und erreicht 2x mit einer Ersetzung (1 Treffer). [->aa<] gibt 0 aus und erreicht 2x mit zwei Ersetzungen (1 Paar). [->+<] erreicht 2x mit drei Ersetzungen (26 Tripel), aber nicht mit zwei. Die Scans finden Lösungen also, wenn es sie gibt.

## Ergebnisse
Zwei Ersetzungen, 5 x + 1-Programme aus dem Langlauf (Checkpoint 20480) und 3 Verschiebe-Programme aus dem Trittstein-Lauf (Checkpoint 16384): Höchstens 2 von 16 bei 2x, 2x + 1 und 3x + 1, keine Lösung.
Drei Ersetzungen, nur 2x, je rund 58 Millionen Tripel: x + 1-Programm 1 höchstens 3 von 16, x + 1-Programm 2 höchstens 2, Verschiebe-Programm höchstens 2. Keine Lösung.
V1 (Doppelmutante löst 2x, P 0,35): nicht eingetroffen. V2 (mindestens 8 von 16 mit zwei Ersetzungen, P 0,45): nicht eingetroffen. V3: entfällt. V4 (Dreifachmutante löst 2x, P 0,30): nicht eingetroffen.

## Bedeutung
Von den Lösungen, die die Suppe tatsächlich hervorbringt, liegt 2x mindestens vier Ersetzungen entfernt, und auf dem Weg dorthin gibt es keine Teilerfolge über 3 von 16. Bei einer Mutationsrate von 1/4096 je Byte und Epoche müssten vier bestimmte Ersetzungen in einer Linie zusammenkommen, ohne dass Selektion die Zwischenstufen hält. Das passt dazu, dass der Langlauf ohne Lernen bis Epoche 46080 keinen einzigen bestandenen 2x-Test zeigt.

## Korrektur
In trittstein_suche.md und in der Vorarbeit von trittstein_VORHERSAGE.md steht, [->++<] sei eine Mutation von [->+<] entfernt. Das stimmt nur, wenn man Einfügen zulässt. BFF mutiert durch Ersetzen einzelner Bytes, und so gezählt sind es drei Ersetzungen. Die Vorhersagedatei bleibt unverändert, die Korrektur steht hier und als Nachtrag in trittstein_suche.md.

## Nachtrag 19.10.2026 (grenze_ERGEBNIS.md)
Alle Scans hier liefen mit 512 Ausführungsschritten, die Suppe nutzt 4096. Gelernte 2x-Lösungen brauchen oft 600 bis 1000 Schritte. Mutanten in 2 oder 3 Ersetzungen Abstand, die 2x erst nach mehr als 512 Schritten richtig ausgeben, wurden nicht gezählt. Die Talbreite von mindestens 4 Ersetzungen gilt deshalb nur für die Grenze 512 und ist für die Suppe nicht geprüft.
