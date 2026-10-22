# mitschnitt2_VORHERSAGE.md

Geschrieben: 21.10.2026, 07:24 Uhr (Europe/Berlin), vor dem Lauf. Anlass: abloesung_ERGEBNIS.md. Post hoc im Verhältnis zu den Seed-Läufen.

## Fragen

1. Bekommen die Nachfolger (N) in der x + 1-Nische tatsächlich mehr Nachkommen als die '++'-Familie (F), und liegt der Vorteil vor allem in den ersten Lebensepochen? Das wäre der Vorsprung bei Geburt.
2. Warum setzt sich F zuerst gegen den Startkopierer (S0) durch?
3. Entstehen die ersten N in der x + 1-Nische selbst, durch Mutation oder Kopie dort, oder wandern sie aus einer anderen Nische ein?

## Lauf

- Lauf A, Seed 2. Das ist nach fester Regel der kleinste Seed mit der frühen Phase.
- soup2b_mitschnitt.py unverändert, Epochen 0 bis 2048, --log_niche 1 (x + 1), learn 256, sonst Parameter wie lern256_A_L256.
- Start: Checkpoint 0 mit der Anfangssuppe, erzeugt wie in soup2b_lern.py: default_rng(2), dazu der Startkopierer auf jedem zweiten Platz. Arbeitskopien und Geburtsmarken beginnen dabei wie in soup2b_lern.py.
- Gerechnet wird auf dem Hub mit 16 Threads, dazu der Wachhalter-Kernel wie in der Seed-Messung.
- M0: Die Checkpoints 1024 und 2048 müssen Byte für Byte gleich A_s2 vom Hub sein. Sonst wird nicht ausgewertet. P = 0,93

## Auswertung (vorab festgelegt)

- Familie eines Individuums nach seinem Erbgut bei Geburt:
  - F: Gerüst {[.>{]++]{>.[{;
  - S0: Gerüst {[.>{]]{>.[{, der Startkopierer;
  - N: Klasse Beinahe oder x + 1 voll nach den Ausgaben unter 4096 Schritten;
  - sonst: Andere.
- Nachkommen eines Individuums: Geburten, deren zugeordneter Elter es ist. Die Zuordnung erfolgt wie in mitschnitt_A: mindestens 56 von 64 Bytes gleich, vorwärts oder rückwärts.
- Alter: Epoche minus Geburtsepoche. Alter 0 ist die erste Epoche mit Prüfung.
- Nachkommenrate je Familie und Alter: Nachkommen je lebendes Individuum und Epoche, getrennt für die Abschnitte 0 bis 1023 und 1024 bis 2048.
- Bestehen je Familie und Alter: Anteil mit passed = 1 als aktiver Partner, aus den protokollierten Paaren.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| M1 | Abschnitt 1024 bis 2048: Die Nachkommenrate von N bei Alter 0 ist mindestens 1,5-mal die von F. | 0,70 |
| M2 | Abschnitt 1024 bis 2048: Bei Alter 4 und mehr ist das Verhältnis N zu F unter 1,2. | 0,50 |
| M3 | Bestehen als aktiver Partner bei Alter 0 im Abschnitt 1024 bis 2048 liegt für F und für N jeweils höchstens 0,1 neben den Offline-Werten aus abloesung_ERGEBNIS.md (F etwa 0,33, N etwa 0,96). | 0,65 |
| M4 | Abschnitt 0 bis 1023: Die Nachkommenrate von F bei Alter 0 ist mindestens 1,5-mal die von S0. | 0,50 |
| M5 | Unter den ersten 1000 Geburten von N in der x + 1-Nische haben mindestens 50 Prozent einen Elter in der x + 1-Nische oder entstehen dort durch Mutation, ohne Elter aus einer anderen Nische. | 0,60 |

## Grenzen

- Ein Seed, eine Nische.
- Die Zuordnung der Eltern beruht auf Byte-Ähnlichkeit. Bei Kopien, die zugleich mutieren, kann sie fehlen.
- Die Nachkommenrate misst Kopien in die protokollierte Nische und aus ihr heraus nur, soweit das Kind in der x + 1-Nische geboren wird. Kopien in andere Nischen fehlen.
