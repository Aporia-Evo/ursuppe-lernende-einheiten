# stufe3_ursache2_VORHERSAGE.md

Geschrieben 21.10.2026 23:43, vor jeder Rechnung. Anlass: stufe3_ursache_ERGEBNIS.md Fassung 2 und ein externer Review dazu. Die Prüfungen folgen dem Vorschlag des Reviews, mit einer Präzisierung zum Kopiertest.

## Präzisierung zum Kopiertest

In soup3.py führt die Wechselwirkung immer das Erbgut aus (soup), nie die Arbeitskopie (pheno). Ob eine gelernte Arbeitskopie kopieren kann, ist für ihre eigene Fortpflanzung deshalb belanglos. Der Test fragt etwas anderes: Könnte ein Programm, das 2x löst, als Erbgut überhaupt fortbestehen? Wenn nicht, wäre eine genetische Übernahme von 2x in dieser Form ausgeschlossen. Das gilt dann nur für diese Lösungen, nicht grundsätzlich.

## Daten

- Die 14 gelernten 2x-Lösungen aus stufe3_ursache.
- Ihre 14 Geburtserbgüter: AF, Epoche 768, Nische 2. Die Lösungen werden mit demselben Verfahren und Seed neu erzeugt, dadurch ist die Zuordnung eindeutig.
- Eine Zufallsstichprobe von 512 Erbgütern derselben Nische (Seed 7) als Bezug für die Population. Sie dient nur als Beschreibung.

Für 4x bekommt soup3.py die Stufe 11. Das ist ein zusätzlicher Zweig in target, die anderen Stufen bleiben unberührt. Prüfung vorab: Die Handlösung `><[->++++<]` besteht 16 von 16, und V2 (Gleichheit ohne Lernen gegenüber soup2b_lern.py) wird wiederholt.

Ungesehene Aufgaben (3x + 1, 4x + 1, 5x + 3, ebenso 5x als möglicher künftiger Test) werden nicht gemessen.

## Prüfungen

Lerner wie in der Suppe: Bit-Bewertung über 16 Eingaben, Annahme bei nicht schlechter, Schrittgrenze 4096, ohne Abkürzung, Abbruch bei 128 Bits. Jedes Leben hat einen eigenen festen Seed. Erfolg heißt 128 Bits innerhalb des Budgets.

- K Kopiertest: Selbstkopietest von soup3.py (selfrep, Schwelle 5 wie im Protokoll) für die 14 Lösungen und die 14 Geburtserbgüter, jeweils vorwärts und mit umgekehrter Bytefolge.
- L Lernen von den 2x-Lösungen aus: je Lösung 64 Leben, Ziele 3x und 4x mit 256 und 1024 Versuchen, 2x + 1 mit 1024.
- G Lernen vom Geburtserbgut direkt: je Erbgut 64 Leben, Ziele 2x, 3x, 4x, 2x + 1 mit 1024 Versuchen. Die Stichprobe der 512 bekommt je 4 Leben.
- S Trittstein bei gleichem Gesamtbudget von 1024 Versuchen, Geburtserbgüter, je 64 Leben:
  - direkt: alle 1024 Versuche bewertet nach 3x;
  - Trittstein: zuerst nach 2x bewertet, bis 2x gelöst ist oder 512 Versuche verbraucht sind; dann Neuberechnung der Bitzahl für 3x und Fortsetzung nach 3x mit dem Rest des Budgets.
  - Gezählt wird nur der Erfolg bei 3x.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| V0 | Handlösung 4x besteht, V2-Wiederholung gleich | 0,95 |
| K1 | Mindestens 12 der 14 Geburtserbgüter bestehen den Kopiertest in mindestens einer Ausrichtung | 0,80 |
| K2 | Höchstens 4 der 14 Lösungen bestehen den Kopiertest in mindestens einer Ausrichtung | 0,70 |
| L1 | Von den 2x-Lösungen zu 3x mit 256 Versuchen: Erfolgsanteil über alle 896 Leben zwischen 0,2 und 0,7 | 0,65 |
| L2 | Zu 4x mit 1024 Versuchen: Erfolgsanteil kleiner als L1 | 0,75 |
| L3 | Zu 2x + 1 mit 1024 Versuchen: Erfolgsanteil höchstens 0,02 | 0,80 |
| G1 | Geburtserbgut direkt zu 2x mit 1024 Versuchen: Erfolgsanteil zwischen 0,02 und 0,4 | 0,60 |
| G2 | Geburtserbgut direkt zu 3x mit 1024 Versuchen: Erfolgsanteil unter 0,02 | 0,75 |
| S1 | Trittstein erreicht 3x mindestens doppelt so oft wie direkt, bei mindestens 10 Erfolgen im Trittstein-Arm | 0,50 |

Lesart:
- K2 erfüllt und K1 erfüllt: Rechnen und Kopieren vertragen sich bei den gefundenen 2x-Lösungen nicht. Das wäre eine Erklärung dafür, dass 2x nicht ins Erbgut übergeht.
- L1 erfüllt: Die kurze Mutationsdistanz wird auch zu schneller Anpassung.
- G2 und S1 erfüllt: Der Zugang zum ersten Schleifenbaustein ist der Engpass, und 2x hilft als Trittstein, auch wenn seine Lernkosten mitgerechnet werden.

Die 14 Programme reichen für eine erste Diagnose, nicht für eine Aussage über die Population.

## Ort und Aufwand

Lokal, 12 Threads, geschätzt unter 30 Minuten.


## Nachtrag 22.10.2026 00:11, nach Ansicht der Ergebnisse, vor der Zusatzrechnung (post hoc)

Anlass: L1 verfehlt. Von den 2x-Lösungen zu 3x in 256 Versuchen gelingen nur 15 von 896 Leben (0,017). Aus den Nachbarzählungen in stufe3_ursache (im Mittel 34 lösende Ersetzungen je Lösung) folgt bei unabhängigem Ziehen etwa 1 − (1 − 34/16384)^256 ≈ 0,41. Vermutung: Die Regel „nicht schlechter“ nimmt Änderungen an, die die Bitzahl für 3x erhöhen, ohne 3x zu lösen. So entfernt sich die Arbeitskopie vom direkten Ein-Schritt-Weg.

Zusatzrechnung D, gleiche 14 Lösungen, je 64 Leben, 256 Versuche, Zufallszahlen wie L 3x_256 (Seed 777, Kennung 1):
- D1 ohne Drift: Jeder Versuch ist eine einzelne Ersetzung an der unveränderten 2x-Lösung, angenommen wird nur eine volle 3x-Lösung. Vorhersage: Erfolgsanteil nahe dem analytischen Wert aus den Nachbarzählungen, also mit Abweichung unter 0,1. P = 0,85.
- D2 Spur des echten Lerners: Bei den erfolglosen Leben von L 3x_256 der Anteil, in dem die Bitzahl am Ende über dem Startwert liegt. Vorhersage: mehr als die Hälfte. P = 0,60.
Ist D1 nahe 0,4 und D2 erfüllt, ist die gierige Annahme nach Bits die Ursache für L1. Das gilt nur für diesen Fall und wird nicht nachträglich zur Vorhersage gemacht.
