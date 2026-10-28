# stufe3_wettstreit_VORHERSAGE.md

Geschrieben am 28.10.2026 gegen 06:34 Uhr, vor jeder Rechnung dieses Versuchs. Den Anlass gibt das Review zu stufe3_konkurrenz. Die Frage: Warum setzt sich die Nullfall-Variante oft gegen die vollständige Lösung V durch, obwohl sie die Prüfung schlechter besteht? Gerechnet wird erst nach Freigabe durch den Nutzer.

## Programme

- V: die vervollständigte Variante aus stufe3_beinahe (voll_hex in beinahe_auswahl.json).
- N: die beobachtete Nullfall-Variante. Sie ist das zweithäufigste Genom in V0_s21 bei Epoche 256, mit 727 Kopien. N gleicht V bis auf Stelle 14, dort steht 0xbc statt `>`. Hex: 7b5b2e3e7b5d3c5b2d3e2b2b3c5dbc6161617b1b616197ed61467261f92beb6161eb61f96172616161463e071b7b358c2b615d3c2b2b3e2d5b3c5d7b3e2e5b7b
- B: der Beinahe-Löser, zum Vergleich in Teil C.

Bekannt aus soup3.py: Eine Mutation trifft jede Stelle mit der Wahrscheinlichkeit 1/4096 je Epoche und setzt dort einen zufälligen Bytewert von 0 bis 255. Bei einer Interaktion läuft das Paarband (a, b) mit der Wahrscheinlichkeit 1,0, wenn a bestanden hat, sonst mit 0,3. Danach werden beide Hälften zurückgeschrieben. Nur der Auslöser a braucht also das Bestehen.

## Teil C: Asymmetrie der Mutationen (ohne Suppe)

Für V, N und B wird jede einzelne Ersetzung geprüft, also jede Stelle 0 bis 63 mit jedem anderen Bytewert, je 16320 Varianten. Für jede Variante werden die Zahl richtiger Eingaben k (2x+1, STEPS 4096), der Nullfall (k = 15, nur x = 0 falsch) und selfrep1 (SK 4242, Index 0, Schwelle ≥ 5) bestimmt. Berichtet werden die Anteile „kopierend voll“, „kopierend Nullfall“ und „sonst“, sowohl insgesamt als auch nur für Stelle 14. Daraus folgen die Raten je Genom und Epoche, mit denen eine einzelne Mutation V in den kopierenden Nullfall überführt und N zurück in einen kopierenden vollen Löser.

| Nr | Vorhersage | P |
|---|---|---|
| C1 | Stelle 14 von V: mindestens 200 der 255 Ersetzungen ergeben kopierenden Nullfall | 0,85 |
| C2 | Von N aus ergeben 1 bis 20 der 16320 Ersetzungen einen kopierenden vollen Löser | 0,65 |
| C3 | Von V aus ergeben mindestens 1,5 % aller Ersetzungen kopierenden Nullfall | 0,75 |
| C4 | Von V aus bleiben mindestens 50 % aller Ersetzungen kopierende volle Löser | 0,55 |
| C5 | Die Rate von V in den kopierenden Nullfall liegt unter 1 % je Genom und Epoche. Mutation allein erklärt dann keinen Einbruch innerhalb von etwa 200 Epochen | 0,85 |

Begründung zu C1: Alle Bytes, die kein Befehl und nicht NUL sind, gehören zur selben Klasse 11 und verhalten sich als Befehl gleich. Bei B steht an Stelle 14 ein `a`.

## Teil D: direkter Wettstreit ohne Lernen

Startzustände sind zustand_s21, zustand_s22 und zustand_s23 aus stufe3_beinahe, also der Einlauf nach 64 Epochen. Nische 4 wird ganz neu besetzt: 8192 Plätze mit V und 8192 mit N, zufällig verteilt. Die übrigen Nischen bleiben, wie sie sind. L = 0, 256 Epochen. Neue Seeds 31, 32, 33 (Start s21, s22, s23). Für diese Seeds ist keine frühere Verwendung vermerkt.

Arme je Seed:
- D_ohne: ohne Punktmutation (THR = 0, gilt für alle Nischen). Interaktionen verändern Genome trotzdem.
- D_mit: mit normaler Punktmutation (THR wie in AF).

Zusammen 6 Arme.

Klassen in Nische 4, jede Epoche nach Identität: V, N, V mit anderer Änderung nur an Stelle 14, Zwilling von V (Stellen 10 bis 53 umgedreht), Zwilling von N, sonst. Alle 8 Epochen zusätzlich nach Funktion: voll, Nullfall, sonst, und die Kopierfähigkeit einer Stichprobe von höchstens 256 je Gruppe.

Je Epoche und Klasse erfasst: Bestehensquote, Zahl der Paare als Auslöser, Zahl der tatsächlich gelaufenen Interaktionen als Auslöser und als Partner. Für jede gelaufene Interaktion innerhalb von Nische 4: Klasse von a und b vorher, Klasse von a und b nachher, summiert über Blöcke von 16 Epochen. Gelaufen oder nicht wird mit derselben Zufallszahl bestimmt wie in soup3.interact, und die Interaktion selbst läuft unverändert über soup3.interact. Die Erfassung liest nur. Gleichheitsprüfung: 16 Epochen mit und ohne Erfassung müssen byteweise gleich sein.

| Nr | Vorhersage | P |
|---|---|---|
| D1 | D_ohne: Nach 256 Epochen ist die Klasse V größer als N, in 3 von 3 Seeds | 0,55 |
| D2 | D_mit: Nach 256 Epochen ist die funktionelle Gruppe „kopierend voll“ kleiner als „kopierend Nullfall“, in 3 von 3 Seeds | 0,45 |
| D3 | Wenn V Auslöser und N Partner ist und die Interaktion läuft, ist der Partner danach in mindestens 50 % der Fälle V (Mittel über alle Arme) | 0,50 |
| D4 | Gelaufene Auslösungen je vorhandenem Genom: Das Verhältnis V zu N liegt zwischen 1,10 und 1,20 (erwartet 1/0,869 = 1,15) | 0,70 |
| D5 | Aus mindestens 1 % der von V ausgelösten Interaktionen geht ein Zwilling von V hervor | 0,40 |

## Grenzen

Ein Paar von Programmen und eine vollständig künstliche Startbesetzung. Ohne Mutation fehlt der Strom neuer Varianten, deshalb ist D_ohne kein Abbild der Suppe. Die Klassen nach Identität erfassen nur die benannten Formen, alles andere fällt unter „sonst“.
