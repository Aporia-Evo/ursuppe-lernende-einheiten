# hub_tempo_ERGEBNIS.md

Gerechnet: 20.10.2026, 18:26:49 bis 18:36:59 UTC auf jh.ide3.de (The Littlest JupyterHub, AMD EPYC 7763, 16 Kerne). Vorhersagen in hub_tempo_VORHERSAGE.md, vor dem Lauf geschrieben.

## Umgebung

- Hub: Python 3.12.6, numba 0.68.0, numpy 2.1.3
- Lokal: Python 3.11.16, numba 0.68.0
- Hochgeladene Dateien per SHA256 auf dem Hub geprüft: soup2b_lern.py d6e458267c2e1024, ck_000008192.npy 11c2c6ea8b4163c7, beide gleich lokal
- Lastmittel vor dem Start 0.00

## Ergebnis

| Lauf | Threads | Checkpoint 8256 gleich eqm_orig | verschiedene Bytes | task_log gleich (ohne Zeitspalte) | s je Epoche (Mittel 8208 bis 8256) |
|---|---|---|---|---|---|
| T16 | 16 | ja | 0 | ja | 1.82 |
| P4_1 | 4 | ja | 0 | ja | 6.85 |
| P4_2 | 4 | ja | 0 | ja | 6.75 |
| P4_3 | 4 | ja | 0 | ja | 6.73 |
| P4_4 | 4 | ja | 0 | ja | 6.72 |
| eqm_orig (lokal, Vergleich) | 12 | | | | 2.61 |

SHA256 des Checkpoints 8256 in allen fünf Hub-Läufen und in eqm_orig: a5a82bd44142341c (Anfang).

Durchsatz: T16 0.549 Epochen je s, P4 zusammen 0.592 Epochen je s, Verhältnis P4 zu T16 1.077.

Der erste Logpunkt (8192) enthält das Kompilieren. Er dauerte 17.4 s bei T16 und 34.6 bis 35.8 s bei P4, mit eigenem Cache je Prozess. Er wird nicht gewertet.

## Abgleich

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| H1 | T16 Byte für Byte gleich eqm_orig | 0.85 | erfüllt |
| H2 | alle vier P4 gleich eqm_orig | 0.85 | erfüllt |
| H3 | T16 zwischen 1.5 und 3.5 s je Epoche, Punktschätzung 2.2 | 0.75 | erfüllt, 1.82 s |
| H4 | Durchsatz P4 höher als T16 | 0.55 | erfüllt, aber knapp: 7.7 Prozent mehr, aus einer kurzen Messung |

## Folgerungen

1. Die Suppe hängt in diesem Stück weder von der Thread-Zahl (4, 12, 16) noch von CPU, Betriebssystem oder Python-Version (3.11, 3.12) ab. Läufe auf dem Hub und lokal sind damit direkt vergleichbar und gegenseitig nachprüfbar. Geprüft ist das nur für 64 Epochen ab einem späten Zustand mit L = 256.
2. Auf dem Hub ist ein einzelner Lauf mit 16 Threads etwa 1.4-mal so schnell wie lokal mit 12 Threads.
3. Vier Läufe zu je 4 Threads bringen kaum mehr Durchsatz als einer mit 16. Der Vorteil von 7.7 Prozent ist zu klein und zu kurz gemessen, um eine Aufteilung darauf zu stützen. Praktischer Unterschied: Einzelläufe zu 16 Threads liefern früher erste fertige Ergebnisse, vier parallele Läufe zu 4 Threads sind gemeinsam fertig.
4. Die Zeiten gelten für den späten Zustand ab Epoche 8192. Frühere Epochen können billiger oder teurer sein. Lokal lag L = 256 im Hauptlauf zwischen 1.2 und 2.8 s je Epoche.
5. Der Hub ist ein TLJH-Server. Alle Nutzer teilen sich dieselbe Maschine. Die gemessenen Zeiten gelten nur, solange sonst niemand rechnet.

## Auf dem Hub verbleibend

~/ursuppe_2b/hub_tempo mit Skript, Startskript run_tempo.sh, fünf Laufordnern und numba-Caches. Kopien der Checkpoints 8256 und Logs liegen lokal unter ursuppe_2b\hub_tempo.
