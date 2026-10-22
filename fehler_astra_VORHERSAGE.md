# fehler_astra_VORHERSAGE.md

Geschrieben 22.10.2026, vor jeder Rechnung. Anlass: Eine externe Prüfung des Repositorys (Stand 831ffad) meldet vier Fehler.

## Bewertung vorab, ohne Rechnung

1. Lernen mit `--select bits` lässt `sbits` auf null, alle Bänder bekommen `p_base`. Der Befund ist richtig, auch in soup2b_lern.py. Betroffene Läufe gibt es nicht: Die einzige `params.json` mit `select=bits` ist bits_s1, aus einer Fassung ohne Lernen.
2. `--resume` nimmt auch `ck_….npy.tmp.npy`. Der Befund ist richtig. Folge wäre ein Absturz beim Lesen der Epochenzahl, kein stiller Fehler. Fortgesetzt wurde nie mit einer übrig gebliebenen Teildatei. Die einzige Teildatei liegt im AF-Vorlauf, der nicht fortgesetzt wurde.
3. Der Endexport des Mitschnitts mischt Zeitpunkte: ID und Erbgut stammen aus der Zeit nach der letzten Wechselwirkung, `cap` und `pheno` noch vom Vorgänger. Der Befund ist richtig. Die Durchsicht aller Skripte und des archivierten Verlaufs zeigt: `lebend_am_ende.npz` wurde einmal geladen, aber nie verwendet. `pheno_ende.npy` wurde nur heruntergeladen. Kein berichtetes Ergebnis hängt davon ab.
4. `--side 1` überschreitet den Paarpuffer. Der Befund ist richtig, betroffen ist kein Lauf, denn es wurde immer mit Seite 128 gerechnet.

Der laufende Hub-Lauf stufe3_vertraeglich nutzt nur Funktionen von soup3.py, die von den Korrekturen nicht berührt werden. Die Korrekturen betreffen nur main().

## Korrekturen

- soup3.py: `--learn > 0` zusammen mit `--select bits` wird abgelehnt. Als Checkpoint gilt nur ein Name der Form `ck_` plus 9 Ziffern plus `.npy`. Verlangt wird `--side >= 2`.
- soup2b_mitschnitt.py: Im Endexport wird für Bänder, die seit dem letzten Prüfschritt neu geboren sind, `cap` = 255 (unbekannt) gesetzt und `pheno` auf ihr Erbgut. Ein neues Feld `zustand_aktuell` markiert sie. Dazu kommen dieselbe Checkpoint-Regel und `--side >= 2`, falls vorhanden.
- soup2b_lern.py bleibt unverändert als Original der Stufe 2b. Dort gilt Fehler 1 weiter, nur als Hinweis dokumentiert.

## Prüfungen und Vorhersagen

| Nr | Prüfung | Vorhersage | P |
|---|---|---|---|
| F1 | Gleichheitstest V2 (L = 0, 64 Epochen, Seed 1) soup3.py neu gegen soup2b_lern.py | gleich | 0,97 |
| F2 | Gleichheitstest V3 (L = 256) ebenso | gleich | 0,97 |
| F3 | soup3.py mit `--learn 1 --select bits` bricht mit Meldung ab | ja | 0,95 |
| F4 | `--resume` in einem Ordner mit einem vollständigen Checkpoint und einer Teildatei mit höherer Nummer lädt den vollständigen | ja | 0,95 |
| F5 | `--side 1` bricht mit Meldung ab | ja | 0,95 |

Lokal, wenige Minuten.
