# stufe3_vertraeglich_VORHERSAGE.md

Geschrieben 22.10.2026 11:23, vor jeder Rechnung. Anlass: stufe3_lerner_ERGEBNIS.md. Keine der 27 neu gelernten 2x-Lösungen kann sich kopieren.

## Frage

Gibt es Programme, die als Erbgut 2x rechnen und sich zugleich kopieren? Und findet ein Lerner sie, wenn er das Kopieren nicht zerstören darf?

## Teil 1: Konstruktion

Grundlage ist der Startkopierer S0 der Suppe: `{[.>{]` an den Stellen 0 bis 5, `]{>.[{` an den Stellen 58 bis 63, dazwischen Füllbytes 'a'. In den Füllbereich kommt an jede mögliche Stelle k ein Rechenbaustein P + C + Q:
- P sind alle Folgen aus `<>{}` mit Länge 0 bis 2 (21 Stück);
- C ist `[->++<]` oder `[>++<-]`;
- Q ist leer oder eines der Zeichen `<>{}` (5 Stück).

Jedes Programm wird auf 2x geprüft, 16 von 16 Eingaben bei Schrittgrenze 4096. Die Programme, die 2x lösen, kommen in den Selbstkopietest (Schwelle 5, vorwärts).

## Teil 2: Lerner mit Kopierschutz

Start: alle Erbgüter der 2x-Nische von AF bei Epoche 768, die den Selbstkopietest vorwärts bestehen, je 1 Leben. Lerner A wie bisher: richtige Bits, nicht schlechter, bis zu 4096 Versuche. Gezählt werden auch Erfolge innerhalb von 1024 Versuchen.

- A: ohne Schutz.
- AK: wie A. Jeder Kandidat, der angenommen würde, muss zusätzlich den Selbstkopietest vorwärts bestehen, sonst wird er verworfen.

Beide Varianten bekommen dieselben Zufallszahlen, Seed 9101. Jede gefundene Lösung wird am unveränderten Endprogramm geprüft: 2x 16 von 16, Selbstkopietest vorwärts und rückwärts.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| T1 | Teil 1 findet mindestens ein Programm, das 2x löst und kopiert | 0,40 |
| T2 | Teil 1 findet mindestens ein Programm, das 2x löst | 0,70 |
| K0 | AK findet in 4096 Versuchen mindestens eine Lösung, die 2x löst und kopiert | 0,30 |
| K1 | AK hat weniger Erfolge als A | 0,85 |
| K2 | Keine Lösung aus A kopiert, wie in den früheren Prüfungen | 0,85 |
| K3 | Jede Lösung aus AK besteht bei der Nachprüfung beide Kriterien, eine Prüfung der Software | 0,95 |

## Lesart

- T1 erfüllt: Verträgliche Programme gibt es. Wird dann K0 verfehlt, ist der Engpass die Erreichbarkeit durch lokale Suche, nicht die Existenz.
- T1 und K0 verfehlt: In dieser einfachen Bauform schließen sich Rechnen und Kopieren aus. Das wäre ein Hinweis, dass die Prüfumgebung geändert werden muss, etwa eine gemeinsame Lage für Rechnen und Kopieren. Bewiesen wäre es damit nicht.

## Ort und Aufwand

Hub (jh.ide3.de), 16 Threads. Grob geschätzt 5 bis 60 Minuten, Teil 2 ist der teure Teil wegen der vielen Kopiertests.


## Nachtrag 22.10.2026 11:25, vor dem Hauptlauf

- Rauchtest lokal mit 32 Startprogrammen und Seed 1 statt 9101. Er gehört also nicht zu den Daten. Teil 1 ist deterministisch und wurde dabei mitgerechnet. Das Ergebnis habe ich nicht angesehen.
- Geprüft im Rauchtest: Der serielle Kopiertest selfrep1 liefert an 64 Erbgütern dieselben Werte wie soup3.selfrep. S0 kopiert mit dem Wert 64. 15237 von 16384 Erbgütern der Nische bestehen den Kopiertest und sind damit Startprogramme in Teil 2.
- Laufzeit: Mit Kopierschutz braucht ein Leben etwa 9 Thread-Sekunden. Die Schätzung oben (5 bis 60 Minuten) war zu niedrig, auf dem Hub mit 16 Threads sind es grob 3 Stunden. Parameter und Vorhersagen bleiben unverändert.
