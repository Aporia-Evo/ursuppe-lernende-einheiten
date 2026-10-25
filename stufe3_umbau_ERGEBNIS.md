# stufe3_umbau_ERGEBNIS.md

Geschrieben 25.10.2026 08:12. Vorhersage: stufe3_umbau_VORHERSAGE.md (25.10.2026 08:06). Lokal gerechnet in 5 Sekunden mit stufe3_umbau.py. Ergebnis in stufe3_umbau_lauf\stufe3_umbau_ergebnis.json.

## Kurzfassung

Der umgebaute Kandidat mit `<[->+++<]` löst 3x auf allen 16 Eingaben und kopiert, bei allen 4 Kandidaten. Alle Zwischenzustände kopieren ebenfalls. 2x geht unterwegs verloren: Außer dem Zustand mit nur Stelle 14 löst kein Zwischenzustand 2x. Die 3x-Bitwerte steigen dagegen auf zwei der sechs Reihenfolgen monoton an. Bei Kandidat k3 reichen 2 Ersetzungen.

## Zustände, Kandidaten k0 bis k2 (identische Werte)

| geänderte Stellen | Stellen 6 bis 14 | löst 2x | löst 3x | Bits 2x | Bits 3x | selfrep1 |
|---|---|---|---|---|---|---|
| keine | `<[->++<]a` | ja | nein | 128 | 84 | 64 |
| 12 | `<[->+++]a` | nein | nein | 96 | 86 | 64 |
| 13 | `<[->++<<a` | nein | nein | 97 | 87 | 64 |
| 12, 13 | `<[->+++<a` | nein | nein | 38 | 54 | 64 |
| 14 | `<[->++<]]` | ja | nein | 128 | 84 | 64 |
| 12, 14 | `<[->+++]]` | nein | nein | 96 | 86 | 64 |
| 13, 14 | `<[->++<<]` | nein | nein | 97 | 87 | 64 |
| 12, 13, 14 | `<[->+++<]` | nein | ja | 84 | 128 | 64 |

Kandidat k3 hat dieselben Werte bis auf eine Stelle: Die Teilmenge 12, 13 (`<[->+++<a`) löst dort schon 3x, mit 128 Bits und selfrep1 64. Der Grund liegt vermutlich in einer passenden Klammer im Füllbereich von k3. Geprüft habe ich das nicht.

## Reihenfolgen

Bei keinem Kandidaten gibt es eine Reihenfolge, in der alle Zwischenzustände 2x lösen. In allen Reihenfolgen kopieren alle Zwischenzustände. Die 3x-Bitwerte entlang der Reihenfolgen, für k0 bis k2:
- 12, 13, 14: 84, 86, 54, 128
- 12, 14, 13: 84, 86, 86, 128, monoton
- 13, 12, 14: 84, 87, 54, 128
- 13, 14, 12: 84, 87, 87, 128, monoton
- 14, 12, 13: 84, 84, 86, 128, monoton
- 14, 13, 12: 84, 84, 87, 128, monoton

Nach Ansicht der Tabelle gezählt, also post hoc: Vier der sechs Reihenfolgen sind für 3x nicht fallend. Gemeint sind alle, die den Zustand 12, 13 nicht berühren.

## Logikvielfalt der 512 gezogenen 2x-Löser nach 512 Epochen

- Verschiedene Byteketten an den Stellen 0 bis 14: 58. Die ursprüngliche Kette `{[.>{]<[->++<]a` haben 429 der 512.
- Verschiedene Befehlsklassen-Skelette über alle 64 Stellen: 77, bei den 4 Kandidaten 4.
- Unter den häufigsten Abweichungen ist `.>{]<[->++<]aaa` mit 5 Exemplaren. Das sieht nach einer um zwei Stellen verschobenen Kopie aus, Vorspann und Baustein sind nach links gerückt. Verschiebungen kommen in der Suppe also vor.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| U0 | Umbau löst 3x bei allen 4 | 0,85 | erfüllt |
| U1 | Umbau kopiert bei allen 4 | 0,80 | erfüllt |
| U2 | mindestens ein Zwischenzustand löst 2x | 0,60 | erfüllt, Stelle 14 allein |
| U3 | keine Reihenfolge mit 2x in allen Zwischenzuständen | 0,80 | erfüllt |
| U4 | alle Zwischenzustände kopieren | 0,40 | erfüllt |
| U5 | höchstens 10 Byteketten an 0 bis 14 | 0,60 | verfehlt, 58 |
| U6 | höchstens 32 Skelette | 0,55 | verfehlt, 77 |

## Deutung, vorläufig

1. Der Umbau von der 2x- zur 3x-Schleife ist in diesem Aufbau mit drei Ersetzungen möglich, ohne dass das Kopieren unterwegs verloren geht. Für 3x gibt es Reihenfolgen ohne fallende Bits. Im eingeschränkten Modell wäre der Weg also unter Regel A mit Kopierschutz gangbar, wenn auf 3x bewertet wird, und das trifft in der 3x-Nische zu.
2. Für 2x ist derselbe Weg nicht neutral. Eine Population in der 2x-Nische hat deshalb keinen Grund, ihn zu gehen. Darin unterscheidet sich das hier von der Idee, die Population erreiche nebenbei Varianten nahe an 3x.
3. Die Bausteinform ist nicht ganz starr. Es gibt 58 verschiedene Anfangsketten und verschobene Kopien. Die große Mehrheit trägt aber unverändert die ursprüngliche Form.
4. Daraus folgt eine neue, prüfbare Frage. Ihre Formulierung ist post hoc und braucht eine eigene Vorhersagedatei: Gelangen genetische 2x-Kopierer über Wechselpaare in die 3x-Nische, und entsteht dort ein genetischer 3x-Löser?

## Grenzen

Nur dieser eine Umbau an Stelle 6 bis 14. Bits sind die Bewertung des Lerners, in der Suppe wirkt die Dreierprüfung. Wie selfrep1 mit einem bestimmten Partner zusammenhängt, ist nicht geprüft.
