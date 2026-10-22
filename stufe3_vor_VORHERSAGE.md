# stufe3_vor_VORHERSAGE.md

Geschrieben 21.10.2026 17:21, vor jeder Rechnung. Grundlage ist stufe3_ENTWURF.md Fassung 3, Abschnitt 8, Punkte 1 bis 4, dazu ein Rauchtest.

## Zweck

Reine Softwareprüfung von soup3.py, bevor irgendein Vorlauf gerechnet wird. Es wird nichts über Evolution oder Lernen ausgewertet. Die ungesehenen Aufgaben 3x + 1, 4x + 1 und 5x + 3 kommen nur als handgeschriebene Lösungen vor, also als Softwarekontrolle. Kein Lauf in der Suppe mit diesen Aufgaben.

## Änderungen in soup3.py gegenüber soup2b_lern.py

soup2b_lern.py bleibt unverändert.

1. target(level, x) bekommt die Stufen 8 (3x), 9 (2x + 1) und 10 (4x + 1). Sie stehen vor der letzten Zeile, Stufe 7 und alles ab 11 ergeben wie bisher 2x² + 1.
2. Die Stufe eines Bandes ist nlev[i // niche_size] statt i // niche_size. nlev wird je Epoche in Python aus dem Zeitplan berechnet. Voreinstellung: nlev[k] = k, damit ist das Verhalten das von soup2b_lern.py.
3. Zeitplan über --levels (feste Stufen je Nische), --rotate (Nummern der wechselnden Nischen), --rot_tasks (Stufen, die rotieren) und --period T. In Phase p = epoch // T hat die k-te wechselnde Nische die Stufe rot_tasks[(k + p) mod len(rot_tasks)].
4. Neuberechnung beim Wechsel: In jeder Epoche, in der sich die Stufe einer Nische gegenüber der Vorepoche ändert, werden für alle nicht neu geborenen Bänder dieser Nische Bitzahl und Maske aus der Arbeitskopie für die neue Stufe berechnet. Das geschieht vor der Abbruchprüfung bei 128 Bits und vor der ersten Annahmeentscheidung. Arbeitskopie, Erbgut, prev und Geburtenzähler bleiben unverändert.
5. Zähler: evaluate und evaluate_mask geben zusätzlich die Zahl der ausgeführten Interpreterschritte zurück. Gezählt wird getrennt für Prüfung und Lernen und für Wechselwirkungen, dazu CPU-Zeit des Prozesses. Die Zähler hängen an das Ende von task_log.csv neue Spalten an: level_now, steps_task, steps_interact, cpu_sec. Die alten Spalten bleiben gleich, die Spalte level zeigt jetzt die tatsächliche Stufe.

## Prüfungen und Vorhersagen

V1 Handlösungen. Für die Stufen 0, 1, 2, 3, 4, 8, 9 und 10 je ein Programm der Form > (b-mal +) < [ - > (a-mal +) < ] mit NUL aufgefüllt. Für x reicht [ - > + < ]. Prüfung mit den Funktionen von soup3.py: 16 von 16 Eingaben richtig, score_bits16 = 128, höchste Schrittzahl unter 4096. Vorhersage: alle 8 bestehen, höchste Schrittzahl unter 300 (bei 5x + 3 und x = 15 grob 64 + 15 · 11 + 10). P = 0,95.

V2 Gleichheit ohne Lernen. soup2b_lern.py und soup3.py mit identischen Argumenten: 3 Nischen, Seite 128, Seed 1, 64 Epochen, L = 0, Protokoll alle 16 Epochen, Checkpoint bei 64. Vergleich: Checkpoint Byte für Byte gleich, Spalten epoch bis pair_frac in task_log.csv identisch. Vorhersage: gleich. P = 0,93.

V3 Gleichheit mit Lernen. Wie V2 mit L = 256. Vorhersage: gleich. P = 0,90.

V4 Wechseltest, direkt an task_step_learn von soup3.py, kleine Suppe mit 2 Nischen zu 4 × 4 Bändern, L = 256.
- Epoche 0, Stufe 2 (2x): Ein Band trägt als Erbgut eine Handlösung für 2x mit einem freien Platz in der Schleife. Danach pscore = 128.
- Epoche 1, Stufe 8 (3x), mit Neuberechnung: pscore des Bandes ist gleich der unabhängig berechneten Bitzahl seiner Arbeitskopie für 3x und kleiner als 128. Die Zahl der Annahmen steigt, Erbgut, prev und Geburtenzähler bleiben unverändert.
- Gegenprobe ohne Neuberechnung: pscore bleibt 128, keine Annahmen. Das bestätigt die Falle.
Vorhersage: alles wie beschrieben. P = 0,90. Ob das Band in Epoche 1 3x tatsächlich lernt, ist nur eine Beobachtung und kein Kriterium.

V5 Rauchtest mit fünf Nischen, kein Vorlauf. Seite 128, Stufen 0, 1 fest, Nischen 2, 3, 4 wechselnd mit 2, 8, 9, Periode 4, 16 Epochen, L = 256, Protokoll jede Epoche, Seed 99 (kein Hauptlauf-Seed). Vorhersage: kein Absturz. level_now folgt dem Zeitplan (Epoche 0 bis 3: 2, 8, 9; 4 bis 7: 8, 9, 2; usw.). Schrittzähler größer 0. Vom Lauf wird nichts zu Lernen oder Bestehen ausgewertet. P = 0,90.
Nebenbei: Sekunden je Epoche bei 16 Threads auf dem Hub. Grobe Erwartung 2 bis 5 s in den ersten Epochen. Das ist kein Kriterium, denn frühe Epochen sind nicht repräsentativ.

## Ort

Hub (jh.ide3.de), Ordner ~/ursuppe_2b/stufe3_vor, 16 Threads, nacheinander. V1 und V4 laufen zusätzlich lokal, weil sie Sekunden dauern.

## Bei Fehlschlag

Fehlgeschlagene Prüfungen bleiben mit Ausgabe erhalten. Ein Fehler in soup3.py wird behoben, die Korrektur als Nachtrag beschrieben und die Prüfung vollständig wiederholt. Kriterien und Parameter ändern sich dabei nicht.


## Nachtrag 21.10.2026 17:36, vor V2, V3 und V5

Ortswechsel: Der Hub ist nicht erreichbar (Proxy meldet 502, danach Zeitüberschreitung; laut Nutzer wohl eine Sicherheitslücke mit Abschaltung). V2, V3 und V5 laufen deshalb lokal mit 12 Threads, nacheinander, Ordner C:\Users\joach\Documents\ursuppe_2b\stufe3_vor. Kriterien und Parameter bleiben gleich, nur --threads ist 12 statt 16. Die Thread-Zahl ändert die Ergebnisse nicht, das hat hub_tempo gezeigt.
V1 und V4 sind lokal bereits gelaufen, beide bestanden (stufe3_vor\v1_v4_lokal.json). Ein zweiter Lauf auf dem Hub entfällt.
Geänderte Nebenerwartung zur Laufzeit bei V5: lokal etwa 4 bis 8 s je Epoche statt 2 bis 5 s. Das ist weiter kein Kriterium.
