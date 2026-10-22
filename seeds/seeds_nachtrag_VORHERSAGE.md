# seeds_nachtrag_VORHERSAGE.md

Geschrieben: 21.10.2026, 06:22 Uhr (Europe/Berlin), nach seeds_ERGEBNIS.md und vor dieser Auswertung. Alles hier ist post hoc. Anlass ist der unerwartete frühe Verlauf in A bei den Seeds 2 bis 5.

## Fragen

1. Ist die frühe Rest-Familie in der 2x-Nische (A, Seeds 2 bis 5, Epoche 1024) im Kern ein einzelnes Programm?
2. Ähnelt sie dem Ausreißer P1 (umkehr_roh.npz G[288]), und lernt sie 2x auf ähnlichem Weg?
3. Woher kommt sie? Ist sie auf die 2x-Nische beschränkt?
4. Woher kommen die Beinahe-Lösungen, die sie verdrängen?
5. Kopieren sich die Beinahe-Lösungen besser als die Rest-Familie?

## Daten und Verfahren

Nur vorhandene Daten: Checkpoints der A-Läufe (Hub) und B-Läufe (lokal) bei 1024 bis 4096, lb-Dateien mit Start- und Endprogrammen der Lernleben. Es gibt keine neuen Suppenläufe und keine neuen Lernleben.

- Nischen: Bänder 0 bis 16383 sind x, 16384 bis 32767 sind x + 1, 32768 bis 49151 sind 2x.
- Genotyp kanonisch: das kleinere von Programm und byteweise umgekehrtem Programm. Rückwärtskopien zählen so als dasselbe Programm.
- Gerüst: nur die Befehlsbytes []+-.,<>{} in ihrer Reihenfolge, Füllbytes entfernt, ebenfalls kanonisch über die Richtung. Familie heißt gleiches Gerüst.
- N1: Für A, Seeds 2 bis 5, Epoche 1024, 2x-Nische: Zahl verschiedener Genotypen und Gerüste, Anteil des häufigsten Gerüsts.
- N2: Levenshtein-Abstand zwischen dem häufigsten Gerüst je Seed und dem Gerüst von P1. Dazu für die Treffer der Lernleben in A 1024 (Seeds 2 bis 5): welche Stellen sich zwischen Start- und Endprogramm ändern, und wie oft dabei ein ']' gelöscht wird.
- N3: Anteil des häufigsten 2x-Gerüsts (Seed für Seed) in den Nischen x und x + 1 bei 1024 und in der 2x-Nische bei 2048, 3072 und 4096.
- N4: Für die Beinahe-Bänder der 2x-Nische bei 2048 (A, Seeds 2 bis 5): Anteil, deren Gerüst bei 1024 in der x + 1-Nische vorkommt, aber nicht in der 2x-Nische.
- N5: Selbstkopier-Test des Suppencodes (selfrep aus soup2b_lern.py, Schwelle 5 wie im Lauf, fester Seed 12345). Je Seed 256 Bänder aus der Rest-Familie bei 1024 und 256 Beinahe-Bänder der 2x-Nische bei 2048.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| N1 | In den Seeds 4 und 5 stellt das häufigste Gerüst mindestens 50 Prozent der 2x-Nische bei 1024. | 0,70 |
| N2 | In mindestens einem der Seeds 2 bis 5 ist das häufigste Gerüst bis auf höchstens 3 Befehle gleich dem von P1. | 0,25 |
| N2b | In mindestens der Hälfte der Treffer aus A 1024 (Seeds 2 bis 5 zusammen) wird ein ']' gelöscht. | 0,60 |
| N3 | Das häufigste 2x-Gerüst hat bei 1024 in der x + 1-Nische einen Anteil unter 5 Prozent, in jedem der Seeds 2 bis 5. | 0,60 |
| N4 | Mindestens 50 Prozent der Beinahe-Bänder der 2x-Nische bei 2048 tragen ein Gerüst, das bei 1024 in der x + 1-Nische vorkommt und in der 2x-Nische nicht. | 0,45 |
| N5 | Der Anteil der Selbstkopierer ist bei den Beinahe-Bändern höher als bei der Rest-Familie, in mindestens 3 von 4 Seeds. | 0,55 |

## Grenzen

Checkpoints sind Momentaufnahmen im Abstand von 1024 Epochen. Ein gemeinsames Gerüst in zwei Nischen zeigt keine Richtung der Wanderung. N4 ist deshalb nur ein Hinweis auf die Herkunft. Herkunft und Verdrängung ließen sich genau nur mit einem Mitschnitt wie in mitschnitt_A klären.


## Zweiter Nachtrag (21.10.2026, 06:23 Uhr, nach N1 bis N4 und N2b, vor den folgenden Rechnungen, post hoc)

Stand: In allen Seeds 2 bis 5 ist das häufigste Gerüst {[.>{]++]{>.[{, also der Startkopierer mit zwei eingefügten '+'. Es stellt auch in den Nischen x und x + 1 einen großen Teil. In den frühen Treffern wird fast immer das ']' an Stelle 5 gelöscht, wie bei P1. Daraus folgen drei zusätzliche Prüfungen:

| Nr | Vorhersage | P |
|---|---|---|
| Z1 | In B (ohne Lernen) hat das Gerüst bei 1024 in jeder Nische und jedem Seed (1 bis 5) einen Anteil unter 5 Prozent. In A Seed 1 ebenfalls unter 5 Prozent in der 2x-Nische. | 0,60 |
| Z2 | Mindestens 50 Prozent der Beinahe-Bänder der 2x-Nische bei 2048 (A, Seeds 2 bis 5) tragen ein Gerüst, das zur selben Zeit (2048) in der x + 1-Nische vorkommt. | 0,60 |
| Z3 | Bis 4096 fällt der Anteil des Gerüsts in allen drei Nischen unter 5 Prozent, in jedem der Seeds 2 bis 5. | 0,50 |
