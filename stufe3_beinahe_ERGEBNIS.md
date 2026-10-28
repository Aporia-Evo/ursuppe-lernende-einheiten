# stufe3_beinahe_ERGEBNIS.md

Geschrieben am 27.10.2026 gegen 23:15 Uhr, nach Abschluss aller Arme. Vorhersage: stufe3_beinahe_VORHERSAGE.md, Fassung 4 mit den Nachträgen 1 bis 3.

Korrekturhinweis (Fassung 2, 28.10.2026 morgens, nach Review): Drei Aussagen sind geändert. (a) Kurven und Zahlen zu G21k beschreiben die funktionelle Gruppe der vollständigen, kopierfähigen Löser. Sie zeigen nicht die Nachkommen von V. Was sich über V selbst sagen lässt, steht jetzt getrennt dabei (exakte Kopien). (b) Die Verdeckungsthese reicht als gemeinsame Erklärung nicht aus, weil der Einbruch auch ohne Lernen auftritt. (c) Die Entstehungsbefunde waren als „fast nichtssagend“ abgewertet. Das war zu stark. Die Fassung 1 bleibt als stufe3_beinahe_ERGEBNIS_fassung1.md erhalten.

## Ablauf

Der Hub-Lauf wurde um 10:42 Uhr gestartet und nach dem Verlust der Verbindung zu ide3 abgebrochen (Nachtrag 2). Seine Daten werden nicht ausgewertet. Neu gerechnet wurde alles lokal von 11:16 bis 23:01 Uhr. Nach der Abbruchregel entfiel Seed 24, weil die Hochrechnung 12,92 h ergab. Es liefen 12 Arme mit den Seeds 21, 22 und 23. Die Schwelle ist „3 von 3“ (Nachtrag 3).

Gleichheitsprüfungen lokal: Treiber gegen soup3 --resume mit je 0 abweichenden Zeilen bei L = 256 und bei L = 0. Mit gegen ohne Protokollierung: gleicher Zustand nach 16 Epochen, bei L = 256 und bei L = 0. Eine Abweichung von der Vorhersagedatei: Dort steht für den ersten Vergleich „nach 4 Epochen“, der Treiber vergleicht aber nach 3 Epochen (768 bis 771). Das war schon im Treiber so angelegt, bevor die Vorhersage geschrieben wurde. Bemerkt habe ich es erst jetzt.

Protokollprüfung: Die Protokollierung führt für jeden Platz mit, ob er ein voller Löser ist. Dieser Stand stimmte bei allen 129 Messungen in allen 12 Armen mit der direkten Zählung überein (maximale Abweichung 0). Außerdem war der Zuwachs an Lösern zwischen zwei Messungen nie größer als die Zahl der dazwischen protokollierten Übergänge (0 Verstöße). Der Protokolltest vor den Armen hatte 0 Ereignisse. Damit ist diese Lücke jetzt geschlossen.

## Ergebnisse je Arm

G21: genetische 2x+1-Löser auf allen 16 Eingaben. Kopierfähig: selfrep1 ≥ 5 mit Partnerseed 4242, geprüft an höchstens 256 zufällig gezogenen Lösern. G21k: hochgerechnete Zahl kopierender Löser. „Neu kopierend“: protokollierte Übergänge zu einem Genom, das vorher in Nische 4 nicht als Löser vorhanden war, mit selfrep1 ≥ 5. Dasselbe Genom kann mehrfach neu entstehen und wird dann mehrfach gezählt. Alle Werte gelten nach 1024 Epochen, außer Gipfel und Epoche mit Bestehensquote ≥ 0,7.

| Arm | G21 | kopierfähig | G21k | Gipfel G21k | Bestehen ≥ 0,7 ab Ep. | Bestehensquote | neu kopierend | markiert |
|---|---|---|---|---|---|---|---|---|
| V0_s21 | 1133 | 0/256 | 0 | 112 (Ep. 136) | 192 | 0.73 | 385 | 2367 |
| V0_s22 | 14994 | 243/256 | 14232.6 | 14255 (Ep. 1000) | 376 | 0.92 | 5402 | 0 |
| V0_s23 | 1280 | 1/256 | 5 | 1347.2 (Ep. 296) | 376 | 0.73 | 1155 | 1204 |
| V256_s21 | 175 | 16/175 | 16 | 4612.2 (Ep. 144) | 136 | 0.94 | 3263 | 742 |
| V256_s22 | 172 | 13/172 | 13 | 6059.6 (Ep. 176) | 160 | 0.93 | 4980 | 43 |
| V256_s23 | 201 | 128/201 | 128 | 5714.2 (Ep. 152) | 144 | 0.94 | 4983 | 78 |
| B0_s21 | 699 | 1/256 | 2.7 | 12 (Ep. 296) | 168 | 0.73 | 337 | 6459 |
| B0_s22 | 1372 | 0/256 | 0 | 11.6 (Ep. 576) | 176 | 0.73 | 317 | 294 |
| B0_s23 | 1466 | 109/256 | 624.2 | 624.2 (Ep. 1024) | 152 | 0.74 | 433 | 261 |
| B256_s21 | 125 | 6/125 | 6 | 25 (Ep. 744) | 112 | 0.94 | 445 | 911 |
| B256_s22 | 113 | 2/113 | 2 | 112.9 (Ep. 784) | 120 | 0.94 | 528 | 1429 |
| B256_s23 | 128 | 4/128 | 4 | 17 (Ep. 512) | 104 | 0.94 | 407 | 630 |

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| E0 | Beide Gleichheitsprüfungen bestanden | 0,90 | erfüllt |
| E1 | V0: Ausbreitung (G21k ≥ 1000) | 0,75 | nicht erfüllt, 1 von 3 |
| E2 | V256: Ausbreitung | 0,60 | nicht erfüllt, 0 von 3 |
| E3 | B0: Entstehung | 0,70 | erfüllt, 3 von 3 |
| E4 | B256: Entstehung | 0,60 | erfüllt, 3 von 3 |
| E5 | Bei B „Lernen hemmt“ | 0,55 | nicht erfüllt, L = 0 höher in 1 von 3 |
| E6 | B0: markierte Plätze ≥ 1000 | 0,70 | nicht erfüllt, 1 von 3 |
| E7 | B256: Bestehensquote ≥ 0,8 | 0,70 | erfüllt, 3 von 3 |

Erfüllt sind 4 von 8. Die Summe der Wahrscheinlichkeiten war 5,5, erwartet waren also etwa 5 bis 6 Treffer. Die Wahrscheinlichkeiten galten für 4 Seeds und die Schwelle „3 von 4“.

## Lesarten

- Entstehung: in allen 6 B-Armen, je 317 bis 528 neue kopierende Übergänge. Die Regel trennt schlecht zwischen seltenem Auftreten und dauerhafter Etablierung. Eines zeigen die Ereignisse aber: Der letzte Schritt zur vollständigen, kopierfähigen Lösung findet unter den tatsächlichen Simulationsregeln statt, und zwar wiederholt. Offen bleiben die Zahl unabhängiger Entstehungen und ihr weiteres Schicksal. Nachtrag (nach dem Review, Auslesen der vorhandenen Protokolle, ohne Vorhersage): 181 bis 220 dieser Übergänge je B-Arm geschahen in der Mutationsphase. Dort hat allein die Mutation an diesem Platz aus einem Nichtlöser einen kopierfähigen Volllöser gemacht. Übergänge in der Interaktionsphase können dagegen auch Abschriften eines schon vorhandenen Lösers mit kleiner Änderung sein. Unter den ersten 500 neuen Genomen jedes B-Arms, die bis etwa Epoche 131 bis 174 reichen, sind 10 bis 17 verschiedene kopierfähige Volllöser.
- Erhalt (G21k > 0 nach 1024): B0 in 2 von 3, B256 in 3 von 3, V0 in 2 von 3, V256 in 3 von 3. Die Endwerte liegen außer bei V0_s22 und B0_s23 zwischen 0 und 128. Sie beruhen auf Stichproben von höchstens 256 Lösern und schwanken von Messung zu Messung stark (siehe Abbildung).
- Ausbreitung (G21k ≥ 1000 nach 1024): nur V0_s22 mit 14233 geschätzten kopierenden Lösern bei einer Bestehensquote von 0,92. Kein Arm mit Lernen.
- Wirkung des Lernens: bei B unentschieden (L = 0 höher in 1, L = 256 höher in 2 von 3), bei V ebenso (L = 0 höher in 1, L = 256 höher in 2 von 3). Abgesehen von V0_s22 und B0_s23 vergleicht dieser Endpunkt kleine, verrauschte Zahlen.

## Beobachtungen (nach Sicht der Daten, nicht vorhergesagt)

1. In allen drei V256-Armen verläuft die Gruppe der vollständigen, kopierfähigen Löser gleich. Sie wächst zunächst rasch bis zu einem Gipfel von 4612 bis 6060 bei Epoche 144 bis 176 und fällt danach auf 13 bis 128. Der Gipfel fällt jedes Mal mit dem Zeitpunkt zusammen, an dem die Bestehensquote 0,7 überschreitet (Epoche 136 bis 160). Am Ende lösen rund 15300 Arbeitskopien die Aufgabe vollständig, aber nur 172 bis 201 Genome. Ob die Gruppe aus Nachkommen von V besteht, zeigen diese Zahlen nicht. Über V selbst sagen nur die exakten Kopien etwas: Sie erreichen höchstens 1295 bis 2053 und verschwinden nach Epoche 392 bis 576.
2. In den V0-Armen ist der erste Gipfel kleiner (112 bei s21, 1529 bei s22 (Epoche 312), 1347 bei s23). Auch hier folgt der Einbruch, wenn die Bestehensquote auf etwa 0,74 steigt. Ohne Lernen kommt dieser Anstieg nicht von V, sondern von anderen Genomen, die die Dreierprüfung oft bestehen. Was das für Genome sind, habe ich nicht untersucht. In einem der drei Seeds (s22) erholt sich die Gruppe der kopierenden Löser ab Epoche 450 und übernimmt die Nische fast vollständig. Exakte Kopien von V gibt es dort nach Epoche 440 nicht mehr. Von wem die übernehmenden Löser abstammen, ist offen.
3. Weil der Einbruch auch ohne Lernen auftritt, reicht die Verdeckungsthese (Paenke, Sendhoff und Kawecki 2007) als gemeinsame Erklärung nicht aus. Allgemeiner ist folgende Möglichkeit: Die Konkurrenz erreicht auch mit unvollständigen genetischen Lösungen eine hohe Bestehensquote. Ein Genom mit 15 von 16 richtigen Antworten besteht die Dreierprüfung schon mit C(15,3)/C(16,3) = 0,8125. Lernen könnte diesen Vorgang beschleunigen. Mit Lernen wird eine Bestehensquote von 0,7 bei Epoche 104 bis 160 erreicht, ohne Lernen bei Epoche 152 bis 376. Belegt ist beides nicht. Wer die vollständigen Löser ersetzt, wurde nicht untersucht. Bestehensquote, Wahrscheinlichkeit einer ausgelösten Interaktion und tatsächliche Vermehrung sind zudem verschiedene Größen. Eine bessere Aufgabenleistung bedeutet nicht automatisch mehr Kopiererfolg im jeweiligen Partnerumfeld.
4. B0_s23 zeigt spät einen steigenden Bestand kopierender Löser (624 bei Epoche 1024, vorher meist unter 10). Ob das eine Ausbreitung wird, lässt sich nach 1024 Epochen nicht sagen. Die Linienmarke trägt dort nur 261 Plätze, die Herkunft ist also offen.
5. Ohne Lernen gibt es viel mehr genetische Volllöser als mit Lernen (699 bis 1466 gegen 113 bis 201), aber fast keiner davon kopiert (0 bis 1 von 256, außer s23 mit 109 von 256). Das erinnert an die nicht kopierenden 3x-Löser in nische3.

## Grenzen

- Ein Checkpoint, ein Beinahe-Löser, 3 Seeds aus derselben Ausgangspopulation.
- Kopierfähigkeit wird mit einem einzigen Partnerseed geschätzt, an höchstens 256 Lösern.
- Die Linienmarke taugt wenig. In V0_s22 steht sie bei 0, obwohl die Nische fast nur aus Lösern besteht. Herkunftsaussagen stütze ich deshalb nicht auf sie.
- pheno_voll ist bei L = 0 bedeutungslos. Ohne Lernen pflegt der Treiber die Arbeitskopien nicht, die Werte bleiben auf dem Stand des Einlaufs.
- Die Endpunkt-Lesarten vergleichen meist kleine, stark schwankende Zahlen.

## Dateien

stufe3_beinahe_auswertung.py, beinahe_auswertung.json, stufe3_beinahe_abbildung.py, stufe3_beinahe_verlauf.png. Rohdaten lokal in stufe3_beinahe_lauf/arme (12 JSON mit allen Messreihen und Ereignissen, 12 NPZ mit Schnappschüssen nach 256, 512, 768 und 1024 Epochen).
