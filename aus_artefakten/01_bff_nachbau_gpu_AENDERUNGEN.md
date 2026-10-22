# Änderungen von Fassung 1 zu Fassung 2 des GPU-Notebooks

Stand 18.10.2026. Fassung 1 (`01_bff_nachbau_gpu.ipynb`) ist nie gelaufen und bleibt unverändert erhalten. Alle Änderungen sind vor jedem GPU-Lauf gemacht, also nicht post hoc.

Geprüft gegen den cubff-Quellcode bei Commit f212e84 (main.cc, common_language.h, Makefile) und gegen `runs/run_bff.py`.

## Was stimmte

- Alle verwendeten Optionen gibt es so: `--checkpoint_dir`, `--save_interval`, `--load`, `--eval_selfrep`, `--log`, `--disable_output`.
- Checkpoints heißen `%010zu.dat`. Die Sortierung als Text ist deshalb richtig.
- `--load` liest die Epoche aus der Datei, `--max_epochs` zählt absolut. Fortsetzen funktioniert also grundsätzlich.
- Das Makefile baut mit CUDA für `sm_75`, passend zur T4.
- Ein Checkpoint hat 8.388.632 Byte (24 Byte Kopf und 2^17 mal 64 Byte), gemessen an `runs/bff/ck2/0000012160.dat`.

## Was geändert ist

1. Drive-Speicher. Fassung 1 schrieb alle 256 Epochen 8 MiB nach Drive und löschte die älteren. Gelöschte Dateien im eingehängten Drive gehen in den Papierkorb und zählen weiter zum Speicher. Über 50 Seeds wären das etwa 22 bis 24 GiB, mehr als ein kostenloses Konto (15 GB) fasst. Fassung 2 hält die laufenden Checkpoints lokal unter `/content/ck` und kopiert nur jeden 4096. und den Endstand nach Drive. Auf Drive wird nichts gelöscht. Obergrenze etwa 1,6 GiB. Kosten: Nach einem Verbindungsabbruch gehen bis zu 4095 Epochen Rechnung verloren.
2. Abstürze zählten als Ergebnis. Fassung 1 prüfte weder den Rückgabecode von cubff noch, ob der letzte Checkpoint vollständig ist. Ein abgeschnittener Checkpoint nach einem Abbruch hätte beim Fortsetzen einen sofortigen Abbruch von cubff ausgelöst, und der Seed wäre als Lauf ohne Übergang gespeichert worden. Fassung 2 prüft die Dateigröße jedes Checkpoints, wertet einen Seed nur, wenn cubff regulär bis 16384 gelaufen ist oder nach dem Übergang gezielt beendet wurde, und bricht sonst mit Fehlermeldung ab, ohne eine Ergebnisdatei zu schreiben. Die Fehlerausgabe von cubff wird je Teillauf in `seedN_stderrM.txt` gesichert.
3. Halb geschriebene Logzeilen. Eine unvollständige letzte CSV-Zeile hätte die Überwachung abstürzen lassen, während cubff weiterläuft. Fassung 2 überspringt solche Zeilen.
4. Fortsetzen. Logs werden genau über `seedN.csv` und `seedN_resumeM.csv` gefunden, nicht über ein Muster, das auch `seed1` und `seed10` zugleich träfe. Aus früheren Teilläufen zählt ein Übergang nur bis zur Epoche des Checkpoints, an dem fortgesetzt wird.
5. Vorhersage. Die Datei nennt jetzt Verfahren, Parameter und Vorwissen und hat für jede Vorhersage eine subjektive Wahrscheinlichkeit. Neu ist V3: Seeds 1 bis 4 wiederholen das CPU-Ergebnis. Das prüft, ob GPU- und CPU-Build dieselben Läufe erzeugen. Die Wahrscheinlichkeiten sind ein Vorschlag und vor dem ersten Start vom Nutzer zu prüfen. Der Zeitstempel ist Europe/Berlin. Zelle 4 startet nur, wenn die Vorhersagedatei existiert.
6. Auswertung. Wilson-Intervall statt Normalnäherung, Prüfung von V1 bis V3, Tabelle `zusammenfassung.csv` auf Drive. Fehlende Werte führen nicht mehr zum Abbruch.

Unverändert: Zelle 1 (Drive) und Zelle 3 (Bauen und Rauchtest), alle Laufparameter (50 Seeds, 16384 Epochen, 512 Epochen Nachlauf, Logintervall 64, Speicherintervall 256).

## Wie getestet

Ohne GPU, mit einem Stellvertreter-Programm, das dieselben Formate schreibt wie cubff (CSV-Kopf, 24-Byte-Kopf der Checkpoints, `--load`). Geprüft wurden drei Fälle:

1. Normaler Lauf mit Übergang und ohne.
2. Absturz mitten im Lauf mit halber Logzeile, danach Fortsetzen ohne lokale Dateien, wie auf einer neuen Colab-Maschine.
3. Abgeschnittener Checkpoint auf Drive.

Alle drei verhielten sich wie vorgesehen. Dabei fiel ein Fehler in meinem ersten Entwurf auf (Größenprüfung nach dem Löschen), der vor der Abgabe behoben wurde.

Nicht getestet: der echte CUDA-Build, die Laufzeit auf der T4, das Verhalten des Drive-Dateisystems. Ob ein fortgesetzter Lauf genau denselben Verlauf nimmt wie ein ununterbrochener, ist nicht geprüft.
