# fehler_astra_ERGEBNIS.md

Geschrieben 22.10.2026. Vorhersage: fehler_astra_VORHERSAGE.md. Gerechnet lokal, Skript fehler_astra_tests.py, Ausgaben in fehler_astra\.

## Ergebnis

Alle vier gemeldeten Fehler sind echt, alle sind behoben. Keiner berührt ein bisher berichtetes Ergebnis.

| Nr | Fehler | betroffene Läufe oder Auswertungen | Korrektur |
|---|---|---|---|
| 1 | Lernen mit `--select bits`: `sbits` bleibt null | keine. bits_s1 lief ohne Lernen | soup3.py lehnt die Kombination ab. soup2b_lern.py bleibt als Original unverändert, der Fehler gilt dort weiter. |
| 2 | `--resume` nimmt Teildateien `ck_….npy.tmp.npy` | keine. Folge wäre ein Absturz, kein stiller Fehler | Als Checkpoint gilt nur `ck_` plus 9 Ziffern plus `.npy` (soup3.py, soup2b_mitschnitt.py) |
| 3 | Endexport des Mitschnitts mischt Zeitpunkte | keine. `lebend_am_ende.npz` wurde einmal geladen, aber nie verwendet | Neugeborene seit dem letzten Prüfschritt bekommen `cap` = 255 und als `pheno` ihr Erbgut, dazu das Feld `zustand_aktuell` |
| 4 | `--side 1` überschreitet den Paarpuffer | keine. Seite immer 128 | soup3.py und soup2b_mitschnitt.py verlangen `--side >= 2` |

## Prüfungen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| F1 | V2 (L = 0) weiter gleich | 0,97 | erfüllt |
| F2 | V3 (L = 256) weiter gleich | 0,97 | erfüllt |
| F3 | `--learn 1 --select bits` bricht ab | 0,95 | erfüllt, mit Meldung |
| F4 | `--resume` übergeht die Teildatei | 0,95 | erfüllt, Fortsetzung ab Epoche 64 aus dem vollständigen Checkpoint |
| F5 | `--side 1` bricht ab | 0,95 | erfüllt, mit Meldung |

Die Korrektur des Mitschnitt-Exports ist nur auf Syntax geprüft und nicht in einem Lauf. Der Mitschnitt wird derzeit nicht benutzt.

Der laufende Hub-Lauf stufe3_vertraeglich nutzt die vorherige Fassung von soup3.py. Die Korrekturen betreffen nur main(), die dort verwendeten Funktionen sind unverändert.

Wie die Prüfung richtig anmerkt, setzt `--resume` die Lernzustände zurück und wiederholt eine Epoche. Das war bekannt und ist in den Protokollen beschrieben.
