# stufe3_nische3_NACHTRAG.md

Geschrieben am 25.10.2026 gegen 14:05 Uhr. Das war vor Abschluss der Arme und vor jeder dieser Rechnungen, aber nach einem Blick auf die Zwischenstände der fertigen Arme. Alles hier ist deshalb post hoc und gehört nicht zur vorab festgelegten Lesart in stufe3_nische3_VORHERSAGE.md. Anlass: das Zwischenfazit des Reviews vom 25.10.

## Schwäche der vorab festgelegten Regel

Die Lesart „Entstehen“ verlangt nur G3x > 0. Sie verlangt weder Kopierfähigkeit noch eine bestimmte Bauform. Ich ändere die Regel nicht, sie wird wörtlich ausgewertet. Im Bericht steht aber, dass sie die gemeinte Frage nach einem verträglichen 3x nicht trifft.

## Drei Fragen

1. Verträgliches 3x: Welche vollständigen 3x-Genome in Nische 3 bestehen den Kopiertest?
   - Datenquelle eins: die Zähler n3_kopie_ok und n3_kopie_n in jeder Messreihe, alle 8 Epochen, über alle Arme summiert. Mehrfachzählungen derselben Individuen sind möglich.
   - Datenquelle zwei: Für jedes G3x-Genom in den Schnappschüssen von Nische 3 (256, 512, 768, 1024) werden selfrep1 (SK 4242, Schwelle 5) und die Stellen 0 bis 20 als Text bestimmt, außerdem der Abstand zum Kandidaten k0.
   - Vorhersage: kein Genom mit selfrep1 ≥ 5 (P 0,75).
2. Transfer zu 2x+1, nur genetisch: Für alle Genome der Schnappschüsse von Nische 4 wird gezählt, wie viele der 16 Eingaben sie für 2x+1 und für 2x richtig beantworten. Daraus folgt die erwartete Bestehensquote der Dreierprüfung, Σ C(k,3)/C(16,3) gemittelt über die Genome, verglichen mit der gemessenen Quote.
   - Vorhersage: In den K0-Armen erklärt die erwartete Quote der Genome die gemessene bis auf ±0,05 (P 0,7). In den K256-Armen liegt die gemessene Quote deutlich über der erwarteten, das spräche für Lernen (P 0,8).
   - Genom und Arbeitskopie derselben Einheit lassen sich aus diesem Lauf nicht vergleichen, Arbeitskopien wurden nicht gespeichert. Dafür wäre eine deterministische Wiederholung eines Arms mit Mitschnitt der Arbeitskopien nötig. Die Entscheidung darüber trifft der Nutzer.
3. Verlust genetischen 2x in Nische 2: aus den Messreihen alle 8 Epochen, genetische Volllöser (g2x[2]) gegen phänotypische Volllöser (pheno_eigen[2]) und die Bestehensquote.
   - Vorhersage: Wo g2x[2] sinkt, bleiben pheno_eigen[2] und die Bestehensquote über 0,9 (P 0,65).
