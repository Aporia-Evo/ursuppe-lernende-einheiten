# Vorhersage: Diagnoselauf mit Mitschnitt (Herkunft, Lernerfolg, Nachkommen)

Geschrieben: 19.10.2026 12:43, vor dem Gleichheitstest und vor dem Lauf.

## Aufbau
Skript soup2b_mitschnitt.py. Es importiert die unveränderten Funktionen aus soup2b_lern.py, die Hauptschleife ist dieselbe. Neu sind nur Kopien des Suppenzustands und das Protokoll. Den Kopierer-Detektor lasse ich weg, er liest die Suppe nur.
Neustart aus lern256_A_L256, Checkpoint 8192, mit frischen Arbeitskopien: Beim Fortsetzen gelten alle Bänder als neu geboren. Die Epoche 8192 wird mit ihren Zufallszahlen noch einmal gerechnet, auf der schon weiterentwickelten Suppe.
Bedingungen wie Lauf A: 3 Nischen (x, x + 1, 2x), L = 256, 4096 Ausführungsschritte, Seed 1, exakte Selektion. Epochen 8192 bis 9216, also 1025 Durchläufe. 12 Threads.
Protokolliert wird die 2x-Nische:
Geburten mit Kennung, Platz, Epoche, Ursache (Mutation, Interaktion, beides), Rolle in der Interaktion (aktiv a oder Partner b), Partner, Ähnlichkeit zum Partner vorwärts und rückwärts (gleiche Bytes von 64), Ähnlichkeit zum eigenen Vorgänger, Erbgut und Erbgut des Partners.
Elternteil: der Partner, wenn die Ähnlichkeit vorwärts oder rückwärts mindestens 56 von 64 beträgt und nicht kleiner ist als die zum Vorgänger. Sonst der Vorgänger, wenn die Ähnlichkeit dazu mindestens 56 ist. Sonst unbekannt. Herkunftsnische = Nische des Elternplatzes.
Erster voller 2x-Lernerfolg (Arbeitskopie hat 128 Bits) mit Epoche, Alter und Arbeitskopie.
Ende jeder Kennung mit Ursache. Alle Paare, an denen die Nische beteiligt ist, mit Ausführung ja oder nein, Testergebnis des aktiven Partners, Fähigkeit beider und Ähnlichkeiten nach der Ausführung.

## Vorbedingung
M0: Nach 64 Epochen ab Checkpoint 8192 sind die Suppen und die Logzeilen (ohne Zeit- und Detektorspalte) von drei Varianten bytegleich: Original soup2b_lern.py, Mitschnitt ein, Mitschnitt aus. P = 0,90. Trifft das nicht zu, starte ich den Lauf nicht und suche den Unterschied.

## Vorab festgelegte Auswertung
Die ersten 128 Epochen (8192 bis 8319) gelten als Einschwingzeit. Sie zählen nicht zur Hauptauswertung.
Programmklassen des Geburtserbguts nach Ausgaben unter 4096 Schritten: Beinahe, x + 1 voll, x, Rest (wie in lernzeit_ERGEBNIS.md).
Frage 1 (Herkunft): Lernerfolge je Herkunft (Klasse, Herkunftsnische, Ursache), jeweils geteilt durch die Zahl der Leben dieser Herkunft, die zum Lernen kamen. Lernversuche je Leben = L mal Lebensdauer in Epochen, bis zum Erfolg.
Frage 2 (danach): Haltedauer nach dem Erfolg, bis zum Ende oder bis zum Laufende (zensiert). Nachkommen = ausgeführte Interaktionen als aktiver Partner a, nach denen das Erbgut von b dem von a vorwärts oder rückwärts zu mindestens 56 von 64 gleicht. Vergleich innerhalb derselben Kennung: Nachkommen je Epoche vor dem ersten Erfolg gegen danach. Nachkommen vor dem Erfolg zählen nicht zum Vorteil der Fähigkeit.

## Vorhersagen
M1: Mindestens 60 % der Lernerfolge nach der Einschwingzeit stammen aus Leben mit Geburtserbgut der Klasse Beinahe. P = 0,60
M2: Bei Leben mit Geburtserbgut Beinahe liegt der Elternplatz in mindestens 80 % der Fälle in der 2x-Nische selbst (örtliche Vermehrung statt Einwanderung). P = 0,75
M3: Innerhalb derselben Kennung ist die Zahl der Nachkommen je Epoche nach dem ersten Erfolg mindestens doppelt so hoch wie vorher. Gepoolt über alle Kennungen, die vor und nach dem Erfolg mindestens eine Epoche lebten. P = 0,65
M4: Nach der Einschwingzeit tragen im Mittel zwischen 0,05 % und 0,3 % der Bänder der 2x-Nische eine gelernte 2x-Lösung. P = 0,80
M5: Nachkommen erfolgreicher Lerner (Elternteil hatte zum Zeitpunkt der Geburt die Fähigkeit) lernen 2x mindestens 1,5-mal so oft wie alle Leben der Nische. P = 0,40

## Vorbehalte
Ein Lauf, Seed 1, nach Neustart. Unterschiede in den Nachkommen sind beschreibend und kein kausaler Nachweis, etwa weil erfolgreiche Lerner schon vorher an günstigen Plätzen sitzen könnten. Der Vergleich innerhalb derselben Kennung mildert das, schließt es aber nicht aus. Die Schwelle 56 von 64 für Elternschaft ist gesetzt und nicht geeicht.

## Nachtrag nach Review, vor einer Prüfung der Elternzuordnung (19.10.2026 13:45, post hoc)
Prüfung: Verteilung der Ähnlichkeit (gleiche Bytes vorwärts oder rückwärts, Maximum) zwischen neuem Band b und altem Erbgut des aktiven Partners a in allen ausgeführten Interaktionen mit verändertem b. Dazu die Verteilung, wie viele Bytes von b sich verändert haben.
E1: Die Verteilung ist deutlich zweigipflig, mit weniger als 5 % der Fälle zwischen 40 und 60 gleichen Bytes. Dann hängt die Zuordnung kaum an der Schwelle 56. P = 0,70
