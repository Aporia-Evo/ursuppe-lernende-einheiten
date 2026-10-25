# stufe3_einpflanzen_ERGEBNIS.md

Korrekturhinweis, Fassung 3: Nachtrag zu den Seeds am Ende ergänzt. Fassung 2: Die Endzeit des Laufs war in Fassung 1 (Commit 8352e33) mit 18:15 Uhr falsch angegeben. Richtig ist etwa 16:20 Uhr Hub-Zeit. Sonst ist nichts geändert.

Geschrieben 24.10.2026 18:22. Vorhersage: stufe3_einpflanzen_VORHERSAGE.md (24.10.2026 08:37). Gerechnet auf dem Hub, von 07:35 bis etwa 16:20 Uhr Hub-Zeit: 24 Arme, je 4 gleichzeitig mit 4 Threads, 75 bis 110 Minuten je Arm. Rohdaten in ursuppe_2b\stufe3_einpflanzen_lauf (Messreihen je Arm als JSON). Die Nischen-Schnappschüsse (arme/*.npz) liegen auf dem Hub. Auswertung mit stufe3_einpflanzen_auswertung.py nach stufe3_einpflanzen_auswertung.json.

## Kurzfassung

Nach der festgelegten Lesart liegt Ausbreitung vor. In allen 8 Kandidatenläufen der Hauptbedingung wuchs die Zahl genetischer 2x-Löser in der 2x-Nische von 8 auf 15361 bis 15438 der 16384 Plätze. Die Bestehensquote stieg von 0,002 auf 0,94. Etwa 97 Prozent der geprüften Löser kopieren. In den Elternläufen entstand kein einziger genetischer 2x-Löser. Auch ein einzelnes eingesetztes Exemplar breitete sich in beiden Ergänzungsläufen über die Nische aus.

## Prüfungen

- E0: Der Treiber ohne Einsetzen ergibt nach 4 Epochen byteweise dasselbe Genom-Array wie soup3.py --resume (0 abweichende Zeilen).
- Kandidaten: Alle 4 lösen 2x und kopieren (selfrep1 = 64). Die Elterngenome lösen 2x nicht und kopieren ebenfalls (64). Abstand Kandidat zu Elterngenom jeweils 8 Bytes.
- Einlauf: Bestehensquote der 2x-Nische nach 64 Epochen 0,00195 (Seed 1) und 0,00232 (Seed 2), G2x = 0 in beiden.
- Zeit: Hochrechnung 8,1 Stunden, also unter 12 Stunden. Seed 2 blieb daher drin. Tatsächlich dauerte es länger, weil die Kandidatenarme langsamer liefen als die Einlaufmessung.

## Hauptbedingung, Kandidatenläufe (8 Kopien)

G2x nach 0, 64, 128, 256 und 512 Epochen, dazu Kopie (gültig/geprüft) und Bestehensquote nach 512 Epochen.

| Lauf | 0 | 64 | 128 | 256 | 512 | Kopie | Bestehen |
|---|---|---|---|---|---|---|---|
| haupt_k0_kand_d8_s1 | 8 | 74 | 392 | 7163 | 15362 | 249/256 | 0.942 |
| haupt_k0_kand_d8_s2 | 8 | 99 | 337 | 7023 | 15429 | 249/256 | 0.947 |
| haupt_k1_kand_d8_s1 | 8 | 74 | 392 | 7152 | 15376 | 250/256 | 0.943 |
| haupt_k1_kand_d8_s2 | 8 | 100 | 341 | 7035 | 15428 | 249/256 | 0.947 |
| haupt_k2_kand_d8_s1 | 8 | 74 | 392 | 7168 | 15361 | 251/256 | 0.942 |
| haupt_k2_kand_d8_s2 | 8 | 99 | 363 | 7095 | 15427 | 249/256 | 0.947 |
| haupt_k3_kand_d8_s1 | 8 | 82 | 464 | 7522 | 15438 | 245/256 | 0.946 |
| haupt_k3_kand_d8_s2 | 8 | 98 | 352 | 6792 | 15422 | 243/256 | 0.948 |

Alle 8 Elternläufe: G2x = 0 an jedem Messpunkt. Die Bestehensquote nach 512 Epochen lag bei 0,0020 (Seed 1) und 0,0011 (Seed 2).

## Ergänzung, Kandidatenläufe (Seed 1)

| Lauf | 0 | 64 | 128 | 256 | 512 | Kopie | Bestehen |
|---|---|---|---|---|---|---|---|
| erg_k0_kand_d1_s1 | 1 | 9 | 20 | 257 | 15428 | 246/256 | 0.945 |
| erg_k0_kand_d64_s1 | 64 | 717 | 7734 | 15522 | 15400 | 250/256 | 0.945 |
| erg_k1_kand_d1_s1 | 1 | 9 | 20 | 257 | 15433 | 243/256 | 0.946 |
| erg_k1_kand_d64_s1 | 64 | 717 | 7758 | 15525 | 15419 | 247/256 | 0.947 |

Elternläufe der Ergänzung: G2x = 0 an jedem Messpunkt.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| E0 | Treiber gleich soup3.py | 0,95 | erfüllt |
| E1 | Bestehensquote nach dem Einlauf zwischen 0,0015 und 0,004 | 0,70 | erfüllt, 0,0020 und 0,0023 |
| E2 | Erhalt | 0,65 | erfüllt, 8 von 8 |
| E3 | Ausbreitung | 0,50 | erfüllt, 8 von 8 über 8 und steigend |
| E4 | Elternläufe G2x höchstens 1 | 0,85 | erfüllt, alle 0 |
| E5 | exaktes Genom seltener erhalten als G2x > 0 | 0,60 | erfüllt, exaktes Genom nach 512 Epochen in 0 Läufen |
| E6 | Kopieranteil unter G2x mindestens 0,8 | 0,60 | erfüllt, 0,97 |
| E7 | 1 Kopie: Aussterben in mindestens 1 von 2 | 0,60 | verfehlt, beide über 15400 |
| E8 | 64 Kopien: G2x über 64 in beiden | 0,55 | erfüllt |

## Einschränkung, nach Ansicht der Daten geprüft

Die 4 Kandidaten sind keine unabhängigen Wiederholungen. Alle bestehen aus dem Kopiervorspann S0, dem Baustein `<[->++<]` an den Stellen 6 bis 13 und gedrifteten Füllbytes, und sie unterscheiden sich untereinander nur in 7 bis 12 Bytes. Bei gleichem Zustand und gleichen Zufallsströmen verlaufen ihre Ausbreitungen deshalb anfangs identisch. k3 weicht ab Epoche 16 von k0 ab, k1 und k2 erst ab Epoche 112 und 96. Unabhängige Variation kommt vor allem aus den beiden Seeds, und auch die stammen aus derselben Ausgangspopulation. Andere Bauformen oder Positionen des Bausteins sind nicht geprüft.

## Deutung, vorläufig

1. Die eingesetzten verträglichen 2x-Programme können sich in diesem Aufbau nicht nur halten, sie übernehmen die Nische in wenigen hundert Epochen fast vollständig, auch aus einem einzigen Exemplar. Sie verändern sich dabei: Das exakte Genom ist nach 512 Epochen in keinem Lauf mehr vorhanden, die Nachfolger lösen aber weiter 2x und kopieren.
2. Die Selektion in der Suppe steht einer genetischen 2x-Lösung also nicht im Weg, jedenfalls nicht dieser Bauform aus diesem Zustand. Das passt zur genetischen Übernahme von x+1 in Stufe 2b.
3. Damit rückt das Entstehen in den Mittelpunkt. Ein solches Programm entsteht in der Suppe offenbar nicht: In AF und in allen Elternläufen gab es nie einen genetischen 2x-Löser. Und der geschützte Lerner findet keines (stufe3_engpass_ABSCHLUSS.md).
4. Eine Entscheidung für Weg 1 folgt daraus nicht automatisch. Sie bräuchte eine eigene Versuchsreihe mit eigener Erfolgsschwelle.

## Grenzen

- Ein Checkpoint, Neustart aus Genomen mit 64 Epochen Einlauf.
- Praktisch eine Programmform, 2 Seeds.
- Nur die 2x-Nische gemessen. Ob sich die Löser über Wechselpaare (cnp 0,05) in andere Nischen ausbreiten, ist nicht erfasst.
- Kopierfähigkeit nur an höchstens 256 Lösern je Messpunkt geprüft.

## Nachtrag zu den Seeds, 25.10.2026

Als Fortsetzungsseeds wurden 1 und 2 verwendet, obwohl die Seeds 1 bis 5 für die späteren Hauptläufe von Stufe 3 reserviert sind. Die Läufe starteten aus den Genomen von AF 768 (Seed 101) und geben deshalb keinen Zustand eines Hauptlaufs wieder. Gemessen wurde nur die 2x-Nische, keine zurückgehaltene Aufgabe. Ich halte das für unschädlich, künftige Fortsetzungen sollten aber Seeds außerhalb von 1 bis 5 verwenden.
