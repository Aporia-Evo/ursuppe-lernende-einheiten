# stufe3_vertraeglich_ERGEBNIS.md

Geschrieben 22.10.2026 12:59. Vorhersage: stufe3_vertraeglich_VORHERSAGE.md mit Nachtrag. Gerechnet auf dem Hub, 16 Threads, Laufzeit 88 Minuten. Rohdaten in ursuppe_2b\stufe3_vertraeglich_lauf\vertraeglich_out.

## Ergebnis in drei Sätzen

Programme, die als Erbgut 2x rechnen und sich perfekt kopieren, gibt es reichlich: Alle 2170 konstruierten Programme, die 2x lösen, kopieren mit dem Höchstwert 64. Der Lerner findet sie trotzdem nie. Ohne Kopierschutz findet er nur Lösungen, die den Kopierer zerstören, mit Kopierschutz findet er in 15237 Leben zu je 4096 Versuchen gar keine Lösung.

## Teil 1: Konstruktion

- 9132 Programme: S0 mit einem Baustein P + C + Q an jeder möglichen Stelle des Füllbereichs.
- 2170 lösen 2x. Alle 2170 davon bestehen den Selbstkopietest, jedes mit dem Wert 64.
- Erfolgreich sind genau die Bauformen, deren Vorspann P netto ein `<` enthält, also `<`, `<{`, `<}`, `{<`, `}<`, dazu jedes Q und beide Schleifen C. Sie funktionieren an jeder Stelle von 6 bis 50.
- Die einfachste verträgliche Lösung ist S0 mit `<[->++<]` irgendwo im Füllbereich. Der Kopiervorspann `{[.>{]` lässt den Datenkopf auf Zelle 1 stehen, `<` setzt ihn auf x zurück, und die Schleife rechnet 2x. Beim Kopieren in der Suppe stört der Baustein nicht.

## Teil 2: Lerner

Startprogramme: 15237 von 16384 Erbgütern der 2x-Nische (AF, Epoche 768), die den Kopiertest bestehen. Je 1 Leben, gleiche Zufallszahlen für beide Varianten.

| Variante | Erfolge in 1024 Versuchen | in 4096 | davon kopieren (vorwärts oder rückwärts) | Annahmen je Leben | abgelehnt wegen Kopierschutz je Leben |
|---|---|---|---|---|---|
| A ohne Schutz | 13 | 46 | 0 | 3957 | 0 |
| AK mit Kopierschutz | 0 | 0 | entfällt | 3279 | 645 |

Die Lösungen aus A sind wieder reine Rechenschleifen, etwa `[.>++<-]{`, `.[>{++<-]-`, `[>++<-]`, `[.>{++<-]]`, `[>+{+<-]`. Die Nachprüfung bestätigt 2x bei allen 46.

## Vorhersagen

| Nr | P | Ergebnis |
|---|---|---|
| T1 Teil 1 findet ein Programm, das 2x löst und kopiert | 0,40 | erfüllt, 2170 Stück |
| T2 Teil 1 findet ein Programm, das 2x löst | 0,70 | erfüllt |
| K0 AK findet eine verträgliche Lösung | 0,30 | verfehlt, 0 Erfolge |
| K1 AK hat weniger Erfolge als A | 0,85 | erfüllt, 0 gegen 46 |
| K2 keine Lösung aus A kopiert | 0,85 | erfüllt, 0 von 46 |
| K3 Lösungen aus AK bestehen die Nachprüfung | 0,95 | nicht anwendbar, keine Lösungen |

## Deutung, vorläufig

1. Rechnen und Kopieren schließen sich in diesem Aufbau nicht aus. Damit ist meine Vermutung aus stufe3_lerner_ERGEBNIS.md widerlegt, die unterschiedliche Lage beim Prüfen und beim Kopieren sei das Hindernis. Ein Baustein von 8 Bytes im Füllbereich genügt.
2. Der Engpass ist die Erreichbarkeit. Zur verträglichen Lösung müssen etwa 8 Bytes zusammenpassen. Vermutlich bringen Teilstücke vorher keine zusätzlichen Bits, gemessen ist das nicht. Gemessen ist, dass mit Schutz je Leben im Mittel 645 sonst angenommene Änderungen abgelehnt werden, weil sie das Kopieren stören. Der zerstörende Weg ist dagegen kurz: Die vorhandene Kopierschleife wird in ein, zwei Schritten zur Rechenschleife umgebaut, und die Bitzahl steigt dabei.
3. Der Lerner arbeitet also in einer Landschaft, in der die verträgliche Lösung auf einer flachen Ebene liegt, die zerstörende in einem steilen Tal daneben. Das passt zu allen bisherigen Befunden: 2x geht nie ins Erbgut über, und gelernte Lösungen kopieren nie.
4. Für die Suppe heißt das: Eine Mutation, die ganze Abschnitte verdoppelt oder verschiebt, könnte den Weg verkürzen. So könnte etwa eine Kopie der vorhandenen Schleife im Füllbereich entstehen und dann umgebaut werden. Das ist bisher nur eine Vermutung.

## Grenzen

Ein Seed und ein Checkpoint. Teil 1 prüft nur eine kleine Familie von Bauformen auf Basis von S0. Wie weit die Erbgüter der Population von den verträglichen Programmen entfernt sind, ist nicht gemessen. Der Kopierschutz prüft nur vorwärts mit Schwelle 5.
