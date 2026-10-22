# stufe3_distanz_ERGEBNIS.md

Geschrieben 22.10.2026 13:49. Vorhersage: stufe3_distanz_VORHERSAGE.md. Gerechnet auf dem Hub, 16 Threads, 86 Sekunden. Rohdaten in ursuppe_2b\stufe3_distanz_lauf\distanz_out\distanz.npz.

## Ergebnis in drei Sätzen

Fast jedes Erbgut der Population (504 von 512) ist etwa 7 Byte-Änderungen von einem Programm entfernt, das 2x genetisch rechnet und kopiert. Verdopplung verkürzt diesen Weg kaum. Die wenigen Erbgüter mit 6 Änderungen haben alle einen Weg, auf dem jeder Zwischenschritt kopiert und die Bitzahl nie sinkt. Der Weg ist also gangbar, aber für den Lerner nicht auffindbar.

## Zahlen

- Erbgüter mit mindestens einem gültigen Ziel: 504 von 512 (0,984). Gültige Ziele je Erbgut im Median: 733.
- d_sub (Änderungen bis zum nächsten verträglichen Programm), Verteilung: 6: 8, 7: 320, 8: 174, 9: 2. Median 7.
- min(d_sub, d_dup), Verteilung: 6: 9, 7: 484, 8: 11. Median 7. Bei 168 Erbgütern ist der Weg mit Verdopplung kürzer, meist 7 statt 8.
- d_sub ≤ 2: 0 Erbgüter.
- d_sub ≤ 6: 8 Erbgüter. Alle 8 haben einen gangbaren Weg: Jeder Zwischenschritt kopiert, und die Bitzahl für 2x sinkt nie.
- Beispiel mit 6 Änderungen: Gerüst `{[.>{]+-{+]{>.[{` wird zu `{[.>{]+-{<[->++<]{>.[{`.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| D0 | mindestens 95 Prozent mit gültigem Ziel | 0,80 | erfüllt, 98,4 Prozent |
| D1 | Median d_sub zwischen 5 und 8 | 0,60 | erfüllt, 7 |
| D2 | weniger als 5 Prozent mit d_sub ≤ 2 | 0,80 | erfüllt, 0 |
| D3 | Verdopplung senkt den Median | 0,30 | verfehlt, Median bleibt 7 |
| D4 | mindestens jedes zehnte Erbgut mit d_sub ≤ 6 hat einen gangbaren Weg | 0,35 | erfüllt, 8 von 8. Die Grundlage sind aber nur 8 Erbgüter. |

## Deutung, vorläufig

1. Die verträgliche Lösung liegt auf einer Hochebene: Es gibt gangbare Wege ohne Verlust der Kopierfähigkeit und ohne Rückgang der Bitzahl. Steigungen, die den Lerner leiten, sind damit aber nicht gezeigt, gemessen ist nur „sinkt nie“.
2. Jeder der etwa 7 Schritte verlangt eine bestimmte Stelle und einen bestimmten Wert, also einen von 16384 möglichen Vorschlägen. Ohne Führung braucht ein einzelner Schritt im Mittel rund 16000 Versuche. Ein Leben hat 256 Versuche. Das erklärt, warum der Lerner sie in Teil 2 des Verträglichkeitstests nie fand. Das ist eine Überschlagsrechnung und wurde nicht eigens gemessen.
3. Verdopplung hilft hier wenig, weil der nötige Baustein `<[->++<]` in den Erbgütern nirgends als Vorlage vorkommt. Die Avida-Befunde zum Nutzen von Verdopplungen setzen voraus, dass brauchbare Information schon vorhanden ist.
4. Für den Entwurf heißt das: Am Mutationstyp liegt es nicht. Entscheidend ist, ob Zwischenschritte zum verträglichen Programm belohnt werden oder ob der Weg kürzer wird.

## Grenzen

Ein Seed, ein Checkpoint, 512 Erbgüter. d_sub ist eine obere Schranke, denn es zählen nur Ziele mit den 50 Bauformen aus Teil 1. Gangbare Wege wurden nur für 8 Erbgüter und nur zum jeweils nächsten Ziel geprüft.
