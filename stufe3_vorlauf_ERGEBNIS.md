# stufe3_vorlauf_ERGEBNIS.md

Geschrieben 21.10.2026 22:32. Vorhersage: stufe3_vorlauf_VORHERSAGE.md. Gerechnet lokal mit Seed 101, 1024 Epochen, Auswertung mit stufe3_vorlauf_auswertung.py. Das Skript wurde vor dem Ansehen der Daten geschrieben. Die Ausgabedateien wurden im Speicher erzeugt, weil die Festplatte voll war.

## Ergebnis nach der Entscheidungsregel

Zu wenig Signal. Es gibt keine Hauptläufe, der Entwurf wird überarbeitet.

Mittlerer pass_frac im Fenster der Epochen 512 bis 1024 in AF (mit Lernen, feste Ziele):

| Aufgabe | pass_frac | full_pheno_frac |
|---|---|---|
| 2x | 0,001921 | 0,001919 |
| 3x | 0,000076 | 0,000076 |
| 2x + 1 | 0,000008 | 0,000002 |

Nur 2x erreicht die Schwelle 0,001, verlangt waren 2 von 3 Nischen. Bei 16384 Bändern je Nische entspricht das etwa 31 Bändern für 2x, gut 1 Band für 3x und weniger als 1 Band für 2x + 1.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| H1 | Signal erfüllt | 0,60 | verfehlt |
| H2 | BF in den Schleifennischen immer 0 | 0,85 | erfüllt (Höchstwert 0) |
| H3 | AF unter 0,005 für alle drei Aufgaben | 0,85 | erfüllt |
| H4 | W32 geeignet, falls Signal | 0,60 | nicht anwendbar |
| H5 | W256 geeignet, falls Signal | 0,60 | nicht anwendbar |
| H6 | 6 bis 15 s je Epoche | 0,70 | erfüllt: W32 11.8, W256 11.9, AF 12.0 s; BF 0.40 s |

## Nur zur Information, nicht gewertet

Die Prüfung der Wechselzeit hätte ohne die Signalbedingung so ausgesehen:

| Lauf | Ereignisse | Anteil spät > früh | Mittel früh | Mittel spät | spät / AF |
|---|---|---|---|---|---|
| W32 | 48 | 0.69 | 0,000047 | 0,000416 | 0.62 |
| W256 | 6 | 0.67 | 0,000062 | 0,000691 | 1.03 |

Beide hätten die Kriterien knapp erfüllt. Getragen wird das fast nur von 2x (spät: W32 0,001157, W256 0,002014).

- Genetisch löst in keinem Lauf ein Band eine Schleifenaufgabe (full_geno_frac in den Schleifennischen immer 0).
- Einstiegsnischen im Fenster, Läufe mit Lernen: x besteht zu etwa 0,80, x + 1 zu etwa 0,70, genetisches x + 1 noch etwa 0,0002. Die Übernahme aus Stufe 2b kam dort erst um Epoche 2048.
- Ohne Lernen (BF): x besteht zu 0,97, x + 1 zu 0,60.

## Störungen

Die Festplatte C: lief während des Vorlaufs voll. Den Platz belegt etwas außerhalb des Projekts. Folge: Der letzte Checkpoint von AF bei Epoche 1024 ging verloren, nur eine Teildatei ck_000001024.npy.tmp.npy blieb, und AF endete mit Fehlercode 1. Das Protokoll von AF ist bis einschließlich Epoche 1024 vollständig. Die Auswertung braucht nur die Protokolle.

## Deutung, vorläufig

Wie in Stufe 2b bekommt nur 2x ein messbares Signal. 3x und 2x + 1 werden fast nie gelernt. Eine naheliegende, noch ungeprüfte Ursache: Lerner und Mutation ersetzen nur Bytes. Von einer 2x-Lösung zu 3x oder 2x + 1 fehlt meist ein eingefügtes '+'. Meine Vermutung in der Vorhersagedatei, 2x + 1 könnte leicht sein, war falsch.

## Nächster Schritt, vorgeschlagen

Ursachenprüfung offline an gelernten 2x-Lösungen: Wie viele einzelne Ersetzungen und wie viele einzelne Einfügungen ergeben 3x oder 2x + 1? Dafür kommt vorher eine eigene Vorhersagedatei.
