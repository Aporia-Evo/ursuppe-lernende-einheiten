# stufe3_ursache_VORHERSAGE.md

Geschrieben 21.10.2026 22:33, vor jeder Rechnung. Anlass: stufe3_vorlauf_ERGEBNIS.md, „zu wenig Signal“. 3x und 2x + 1 werden fast nie gelernt.

## Frage

Liegt es daran, dass Lerner und Mutation nur Bytes ersetzen können? Anders gefragt: Sind gelernte 2x-Lösungen von 3x und 2x + 1 meist nur durch ein eingefügtes Byte entfernt und durch eine Ersetzung kaum erreichbar?

## Daten

Erbgut der 2x-Nische (Nische 2) aus AF, Checkpoint Epoche 768, Seed 101. Das ist der letzte vollständige AF-Checkpoint im Fenster. Alle 16384 Bänder.

Ungesehene Aufgaben (3x + 1, 4x + 1, 5x + 3) werden nicht berührt. Geprüft werden nur die Trainingsaufgaben 3x und 2x + 1.

## Verfahren

1. Gelernte 2x-Lösungen erzeugen. Für jedes Erbgut läuft der Lerner aus soup3.py mit der Regel der Suppe: Bit-Bewertung über 16 Eingaben, Annahme bei nicht schlechter, Schrittgrenze 4096, ohne Abkürzung. Das Budget sind 1024 Versuche, die Zufallszahlen kommen je Band aus einem festen Seed. Gesammelt werden alle Arbeitskopien, die 2x voll lösen (128 Bits). Doppelte Programme werden zusammengefasst. Sind es mehr als 300 verschiedene, werden 300 zufällig mit festem Seed gezogen.
2. Für jede Lösung werden alle einzelnen Nachbarn geprüft:
   - Ersetzung: 64 Stellen × 255 andere Werte;
   - Einfügung: Byte v an Stelle p, der Rest rückt nach rechts, das letzte Byte fällt weg (64 × 256);
   - Löschung: Stelle p entfällt, der Rest rückt nach links, am Ende kommt NUL (64).
3. Ein Nachbar löst eine Aufgabe, wenn er alle 16 Eingaben richtig hat, bei Schrittgrenze 4096.
4. Kennzahlen je Aufgabe und Art des Schritts:
   - Anteil der Lösungen mit mindestens einem lösenden Nachbarn;
   - mittlere Zahl lösender Nachbarn je Lösung.

Kontrolle: Die Handlösung für 2x (`><[->++<]`) muss durch Ersetzung 0 und durch Einfügung mindestens einen Nachbarn für 3x und für 2x + 1 haben. Das ist eine Softwareprüfung der Nachbarschaftsfunktionen.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| U0 | Kontrolle mit der Handlösung wie beschrieben | 0,95 |
| U1 | Mindestens 30 verschiedene gelernte 2x-Lösungen | 0,80 |
| U2 | 3x: Anteil der Lösungen mit lösendem Einfügenachbarn mindestens dreimal so hoch wie mit lösendem Ersetzungsnachbarn | 0,60 |
| U3 | 2x + 1: dasselbe | 0,60 |
| U4 | Ersetzungsnachbarn: weniger als 20 Prozent der Lösungen haben einen für 3x, ebenso für 2x + 1 | 0,65 |

Sind U2 und U3 erfüllt, ist Einfügen ein wahrscheinlicher Engpass. Dann wäre ein Lerner mit Einfügen und Löschen der nächste Entwurfsschritt. Sind sie verfehlt, liegt die Schwierigkeit woanders, etwa in der Struktur der gelernten Lösungen, und Einfügen allein hilft nicht. Beides beweist nichts über die Suppe selbst, denn dort können auch Kopierfehler Bytes verschieben.

## Ort und Aufwand

Lokal oder auf dem Hub, je nachdem, was erreichbar ist. Grob geschätzt einige Minuten. Bedingung ist, dass auf C: wieder mindestens 1 GB frei ist, weil numba Cache-Dateien schreibt.

## Bei Fehler

Fehlschläge bleiben erhalten und werden dokumentiert, Parameter werden nicht nachträglich geändert.
