# Vorhersage: Breite des Tals zu 2x (Zwei-Mutationen-Nachbarschaft), post hoc zum Pilot

Geschrieben: 19.10.2026, 0:39, vor der Rechnung.
Methode: Für die 5 häufigsten voll richtigen x + 1-Programme aus dem Langlauf (validierung_s1, Checkpoint 20480) und die 3 häufigsten Verschiebe-Programme aus trittstein_s1 (Checkpoint 16384) werden alle Paare von zwei Positionen mit je einem von 11 Werten (10 BFF-Befehle und Füllbyte 'a') gesetzt, also rund 248 000 Doppelmutanten je Programm. Gezählt wird, wie viele 2x (und 2x + 1, 3x + 1) auf allen 16 Eingaben richtig machen, sowie das Maximum an richtigen Eingaben. 512 Schritte wie in den früheren Nachbarschaftsanalysen.

V1: Für mindestens eines der 8 Programme gibt es eine Doppelmutante, die 2x auf 16 von 16 löst. P = 0,35
V2: Das Maximum für 2x liegt über alle Doppelmutanten bei mindestens 8 von 16. P = 0,45
V3: Falls V1 zutrifft, enthält die Lösung eine neue Schleife außerhalb des Kopierers. P = 0,85

## Nachtrag vor dem Drei-Mutationen-Scan (19.10.2026 00:40)
Ergebnis bis hier: V1 und V2 nicht eingetroffen, Maximum 2 von 16 bei allen 8 Programmen. Positivkontrollen: [->+a<] erreicht 2x mit einer, [->aa<] mit zwei Ersetzungen, beide Scans finden das. Korrektur: [->++<] ist von [->+<] drei Ersetzungen entfernt, nicht eine (Einfügen gibt es bei BFF-Mutation nicht).
Nächster Scan: alle Tripel aus 64 Positionen und 11 Werten, nur Ziel 2x, für 2 x + 1-Programme, 1 Verschiebe-Programm und die Kontrolle [->+<] (dort muss es Lösungen geben).
V4: Für mindestens eines der 3 entwickelten Programme gibt es eine Dreifachmutante, die 2x auf 16 von 16 löst. P = 0,30
