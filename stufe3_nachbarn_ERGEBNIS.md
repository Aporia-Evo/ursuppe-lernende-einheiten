# stufe3_nachbarn_ERGEBNIS.md

Geschrieben 25.10.2026 08:00. Vorhersage: stufe3_nachbarn_VORHERSAGE.md (25.10.2026 07:54). Gerechnet auf dem Hub mit 16 Threads in 37 Sekunden. Geprüft wurden 2052 Programme mit je 16320 Einzelersetzungen. Rohdaten in ursuppe_2b\stufe3_nachbarn_lauf\nachbarn.npz, Skript stufe3_nachbarn.py.

## Kurzfassung

Nach der festgelegten Lesart: Nein. Unter 2048 gezogenen genetischen 2x-Lösern aus 8 Ausbreitungsläufen und den 4 eingesetzten Kandidaten hat kein Programm einen Ersetzungsnachbarn, der 3x löst und kopiert. Nur 4 Programme haben überhaupt 3x-Nachbarn, zusammen 8. Alle entstehen durch eine Änderung im Kopiervorspann und kopieren nicht mehr. Die 2x-Löser sind sehr robust: Rund 84 Prozent ihrer Einzelersetzungen lassen 2x erhalten. Die Population ist mit der Zeit deutlich vielfältiger geworden, aber diese Wanderung hat in 512 Epochen keine Varianten nahe an 3x hervorgebracht.

## Zahlen

| Zeitpunkt | Programme | mit 3x-Nachbar | mit kopierfähigem 3x-Nachbar | Median n2 | verschiedene Genome je 64er-Stichprobe, Median |
|---|---|---|---|---|---|
| Kandidaten (0) | 4 | 0 | 0 | 13705 (Werte 13705, 13705, 13705, 14197) | - |
| 64 Epochen | 512 | 0 | 0 | 13705 | 18.5 |
| 128 Epochen | 512 | 2 (6 Nachbarn) | 0 | 13705 | 33.0 |
| 256 Epochen | 512 | 0 | 0 | 13952 | 46.0 |
| 512 Epochen | 512 | 2 (2 Nachbarn) | 0 | 13952 | 61.5 |

Von 16320 möglichen Einzelersetzungen erhalten im Median 13705 bis 13952 die 2x-Leistung.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| F0 | Kandidaten ohne kopierfähigen 3x-Nachbarn | 0,90 | erfüllt |
| F1 | Lesart Ja | 0,30 | nicht eingetreten |
| F2 | Lesart Nein | 0,40 | eingetreten |
| F3 | Median n2 nach 512 mindestens wie bei den Kandidaten | 0,55 | erfüllt, 13952 gegen 13705 |
| F4 | Median verschiedener Genome nach 512 mindestens 32 | 0,60 | erfüllt, 61.5 |
| F5 | Stelle der 3x-Nachbarn überwiegend im Bausteinbereich | 0,60 | nicht anwendbar, es gibt keine kopierfähigen 3x-Nachbarn |

## Beschreibung der 3x-Nachbarn, post hoc

Diese Prüfung ist nach Ansicht der Zahlen gerechnet worden. Alle 8 Nachbarn, die 3x lösen, entstehen durch eine Ersetzung im Kopiervorspann an den Stellen 0 bis 5, keiner durch eine Änderung im Baustein:
- Zwei Programme (`\x01Q.>{4<[->++<]…` und `\x01W.>{l<[->++<]…`, beide schon mit verändertem Vorspann) haben je 3 solche Nachbarn: Stelle 0 oder 1 wird zu `}`, oder Stelle 4 wird zu `,`.
- Zwei Programme (`{[.>ê]<[->++<]…` und `{[.>T]<[->++<]…`) haben je einen: Stelle 5 wird von `]` zu `,`.

Das Programm rechnet dann offenbar die 2x des Bausteins plus einmal x über den umgelenkten Kopiermechanismus und kopiert dafür nicht mehr. Das ist derselbe Zielkonflikt zwischen Rechnen und Kopieren wie in der Engpassreihe.

## Deutung, vorläufig

1. Die Idee neutraler Netze bestätigt sich hier nur zur Hälfte. Die Population wandert tatsächlich: Sie ist robust (84 Prozent neutrale Nachbarn), und ihre Vielfalt steigt von 18 auf 61,5 verschiedene Genome je Stichprobe. Die Wanderung findet aber fast nur im Füllbereich statt und bringt in 512 Epochen keinen Löser hervor, der einen Schritt von kopierfähigem 3x entfernt ist.
2. Eine Variante wie `[->++a<]`, die einen Schritt von 3x entfernt wäre, braucht eine Einfügung. Die Mutation in soup3 ersetzt nur Bytes. Einfügungen könnten höchstens über verschobene Kopien bei Interaktionen entstehen, und das ist hier nicht beobachtet.
3. Nach der Regel in der Vorhersagedatei ist Schritt 2, Einpflanzen mit Messung der 3x-Nische, damit nicht angezeigt.

## Grenzen

- Praktisch eine Programmform aus einem Checkpoint, 2 Seeds, 512 Epochen.
- Nur Einzelersetzungen, keine Doppelschritte, keine Einfügungen.
- Gezogen wurden 64 Löser je Lauf und Zeitpunkt aus bis zu 15400. Seltene Varianten können fehlen. Bei 512 gezogenen Programmen je Zeitpunkt und 0 Funden liegt die obere 95-Prozent-Schranke für den Anteil solcher Löser bei etwa 0,6 Prozent.
- Robustheit ohne Kopierprüfung.
