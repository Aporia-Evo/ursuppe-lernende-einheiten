# Ergebnis: Abgleich der Prüfprogramme (kein Evolutionslauf)

Vorhersage: abgleich_VORHERSAGE.md, vor der Rechnung geschrieben. Gerechnet am 19.10.2026.

## Gleichheit der Prüfprogramme
Das Prüfprogramm der Suppe (soup2b_lern.py, direkt importiert) und meine Offline-Kopie liefern identische Ergebnisse. Das gilt für alle 8 benannten Bänder und 8000 Stichproben-Bänder, alle 16 Eingaben, 512 und 4096 Schritte: gleiches Band nach der Ausführung (alle 128 Bytes), gleiche Ausgabe, gleiche Bits. Die Befehlstabelle ist identisch, ebenso die Belegung (Zelle 0 = x, Zellen 1 bis 63 = 0, Programm ab Zelle 64, Ausgabe Zelle 1). Die instrumentierte Kopie für die Abbruchgründe ist ebenfalls bandgleich.

## Benannte Programme
P1 (gelernte 2x-Lösung): voll richtig bei 512 und 4096, endet immer hinten hinaus, braucht bis zu 506 Schritte.
P2 (gelernte 2x-Lösung): voll richtig bei 512 und 4096. Bei 512 erreicht sie für x = [14, 15] die Schrittgrenze, die Ausgabe ist dann aber schon fertig. Bei 4096 endet sie hinten hinaus nach bis zu 548 Schritten.
G1, G2 (Start-Erbgut, x + 1-Programme): 89 Bits, enden nach höchstens 123 Schritten an einer offenen ].
[->++<]: voll richtig, bis 212 Schritte. [->+<] und [->+a<]: geben x aus (88 Bits). Kopierer: 96 Bits, endet meist an einer offenen [.

## 512 gegen 4096 Schritte in den Stichproben
Anteil Bänder mit anderer Ausgabe auf mindestens einer Eingabe: 2x-Nische 0,25 %, x + 1-Nische 0,05 %, zufällig aus 256 Werten 0 %, zufällig aus Befehlsbytes 3,3 %. Keine volle 2x-Lösung in den Stichproben, bei keiner Schrittzahl.
Im Erbgut der Nischen enden 98 % der Läufe an einer offenen ] und brauchen weniger als 512 Schritte.

## Vorhersagen
A1 (identische Bänder, P 0,90): eingetroffen.
A2 (P1 und P2 auch in der Suppe volle 2x-Lösungen, P 0,90): eingetroffen.
A3 (mindestens 1 % der 2x-Nische weicht zwischen 512 und 4096 ab, P 0,40): nicht eingetroffen, 0,25 %.
A4 (Kontrollen wie erwartet, P 0,95): eingetroffen.

## Verzweigung (Fassung 2, nach Review am 19.10.2026 korrigiert)
Ein Unterschied zwischen den beiden Prüfprogrammen ist für die geprüften Bänder, Eingaben und Schrittzahlen nicht zu finden. Gemeinsame Fehler beider Kopien und Fehler außerhalb des Prüfprogramms erfasst der Abgleich nicht. Dazu gehören die Lernschleife der Suppe mit Überspringen und vorzeitigem Abbruch, das Fortbestehen der Arbeitskopie über Epochen und die Zählung von full_pheno_frac.
Die beiden bekannten 2x-Lösungen bestehen auch bei 512 Schritten. Sie brauchen aber 506 bzw. bis zu 548 Schritte bis zum regulären Ende, weil die Ausführung bei Zelle 0 beginnt, 64 leere Zellen durchläuft und die Schleife bei x = 15 fünfzehnmal dreht. Die Grenze von 512 liegt also nahe an der Laufzeit echter 2x-Lösungen und könnte langsamere Lösungen ausschließen. Ob sie die Nulltreffer des Offline-Tests erklärt, ist offen. "Erfolg nur mit 4096" ist nicht nachgewiesen.
Die 0,25 % beim gewöhnlichen Erbgut entscheiden diese Frage nicht, seltene gelernte Arbeitskopien können ganz andere Laufzeiten haben.
Nächster Schritt: gepaarter Offline-Lerntest mit Grenze 512 und 4096 während des Lernens. Die Endprogramme werden unter beiden Grenzen geprüft. Die Zahl der Leben wird vorab nach der benötigten Trennschärfe festgelegt.

## Korrekturhinweis
Fassung 1 sagte, ein Fehler im Code sei ausgeschlossen und der Offline-Test sei gegen die gesuchten Lösungen verzerrt gewesen. Beides war stärker, als die Daten tragen. Fassung 1 bleibt als frühere Artefaktversion erhalten.
