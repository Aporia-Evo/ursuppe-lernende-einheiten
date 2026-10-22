# hub_tempo_VORHERSAGE.md

Geschrieben: 20.10.2026, etwa 20:30 Uhr (Europe/Berlin), vor jeder Rechnung auf dem Hub.

## Zweck

Bevor A gegen C auf dem Uni-JupyterHub (jh.ide3.de, AMD EPYC 7763, 16 Kerne, 62 GiB RAM) laufen darf, sind zwei Dinge zu klären:

1. Rechnet der Hub dieselbe Suppe wie der lokale Rechner, Byte für Byte?
2. Wie schnell ist er, und wie teilt man die 16 Kerne am besten auf?

Das ist ein technischer Vorlauf. Er zählt nicht als Ergebnis zur Lernfrage.

## Vergleichsbasis (schon vorhanden, wird nicht neu gerechnet)

Der lokale Lauf eqm_orig vom 19.10.2026 lief mit soup2b_lern.py ab lern256_A_L256/ck_000008192.npy mit diesen Parametern:

- 64 Epochen bis 8256, seed 1, 3 Nischen zu 128 × 128, cnp 0.05, steps 4096, p_succ 1.0, p_base 0.3, learn 256
- log_every 16, ck_every 64, resume, 12 Threads
- numba 0.68.0, Python 3.11.16

Die Zeiten je Epoche liegen bei 2.55 bis 2.63 s an den Logpunkten 8208 bis 8256. Der Wert bei 8192 (9.87 s) enthält das Kompilieren und wird nicht gewertet.

## Verfahren

1. soup2b_lern.py unverändert und ck_000008192.npy über die Jupyter-Dateischnittstelle nach ~/ursuppe_2b/hub_tempo/ hochladen. Nach dem Hochladen die SHA256-Prüfsummen beider Dateien auf dem Hub gegen die lokalen prüfen.
2. Lauf T16: ein Prozess mit --threads 16. Alle anderen Parameter wie eqm_orig, Ausgabe in hub_tempo/T16 mit eigener Kopie des Checkpoints.
3. Nach dem Ende von T16 die Läufe P4_1 bis P4_4: vier Prozesse gleichzeitig, je --threads 4, sonst identisch, je eigener Ordner.
4. Jeder Prozess bekommt ein eigenes NUMBA_CACHE_DIR, damit sich die Caches nicht stören.
5. Gestartet wird alles über ein Startskript mit nohup, das eine Statusdatei schreibt. Überwacht wird nur lesend über die Dateischnittstelle.
6. Abbruch, falls das Ganze länger als 30 Minuten dauert. Ein Abbruch wird als Nachtrag dokumentiert.

## Messgrößen

- Gleichheit: ck_000008256.npy jedes Hub-Laufs gegen eqm_orig/ck_000008256.npy, Byte für Byte. Dazu task_log.csv in allen Spalten außer sec_per_epoch.
- Tempo: Mittel von sec_per_epoch an den Logpunkten 8208, 8224, 8240 und 8256.
- Durchsatz: Epochen pro Sekunde über alle gleichzeitig laufenden Prozesse. T16: 1 / s. P4: Summe der vier Werte 1 / s.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| H1 | T16 ist Byte für Byte gleich eqm_orig (Checkpoint 8256 und task_log ohne Zeitspalte). | 0.85 |
| H2 | Alle vier P4-Läufe sind ebenfalls gleich eqm_orig. | 0.85 |
| H3 | T16 braucht zwischen 1.5 und 3.5 s je Epoche. Punktschätzung 2.2 s. | 0.75 |
| H4 | Der Durchsatz von P4 (vier Läufe zu 4 Threads) ist höher als der von T16. | 0.55 |

Zu H1 und H2: Der Zufall ist hashbasiert nach seed, Epoche und Platz, die Rechnung ist ganzzahlig. Thread-Zahl, CPU und Betriebssystem sollten deshalb nichts ändern. Ein Restrisiko bleiben Stellen, an denen die Reihenfolge paralleler Schritte das Ergebnis berührt. Lokal wurde bisher nur bei gleicher Thread-Zahl (12) verglichen.

Zu H3 und H4: Das sind grobe Schätzungen. Die Kerne des EPYC takten eher niedriger als Desktop-Kerne, es sind aber 16 statt 12 Threads. Lange Lernschleifen sind ungleich lang, deshalb könnte ein Prozess mit 16 Threads öfter auf den langsamsten warten. Das spräche für P4.

## Was aus dem Ergebnis folgt

- H1 oder H2 verfehlt: Auf dem Hub laufen keine Hauptläufe, bis klar ist, ab welchem Logpunkt und in welcher Größe die Läufe auseinandergehen.
- H1 und H2 erfüllt: Die schnellere Aufteilung (T16 oder P4) wird für A gegen C verwendet. Aus den Sekunden je Epoche folgt, ob 3 oder 5 Seeds in eine Nacht passen. A gegen C startet erst nach eigenem OK und eigener Vorhersagedatei.

## Kosten

T16 etwa 3 Minuten, P4 etwa 5 bis 10 Minuten, dazu Hochladen und Kompilieren. Auf dem Hub bleiben etwa 6 Ordner mit je rund 6 MB.
