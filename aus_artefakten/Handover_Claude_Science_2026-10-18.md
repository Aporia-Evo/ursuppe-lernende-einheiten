# Handover an Claude Science: von 05-DP zur Ursuppe mit lernenden Einheiten

Stand: 18. Oktober 2026, Europe/Berlin. Übergabe aus einer Claude-Sitzung, die am 12. Oktober mit dem Review des Projekts "Mininetze" begann. Das Handover an Astra vom 17. Oktober (`Handover_Astra_2026-10-17.md`, im Paket der Vorgängersitzung) deckt alles bis zum Gedächtnis-Test ab. Dieses Dokument setzt dort an.

## 1. Arbeitsregeln

Diese Regeln trägt der Nutzer mit, sie gelten weiter:

- Vor jeder Rechnung eine Datei `*_VORHERSAGE.md` mit Uhrzeit, Verfahren, Parametern und Vorhersagen samt subjektiver Wahrscheinlichkeit schreiben.
- Literatur prüfen, bevor etwas als neu gilt.
- Alles, was nach Sicht der Ergebnisse dazukommt, als post hoc kennzeichnen. Vorläufe offenlegen.
- Fehlgeschlagene oder abgebrochene Läufe aufbewahren und als Nachtrag dokumentieren, ohne Parameter nachträglich zu ändern.
- Keine EEG-Auswertung, keine Autoren anschreiben, nichts veröffentlichen. Originalstände erhalten.
- Texte schlicht formulieren: keine Gedankenstriche, keine inszenierten Gegensätze, keine dekorative Fettschrift. Der Nutzer verwendet dafür den Skill /humanizer.
- Der Nutzer will Werkzeuge und Zugriff, keine starren Workflow-Plugins.

Der Nutzer studiert Wirtschaftsinformatik und arbeitet am liebsten mit Modellen, die etwas klären oder einen praktischen Nutzen haben. Er denkt von unten nach oben und bevorzugt Systeme, die wachsen und sich entwickeln. Mit NEAT, TensorNEAT und JAX hat er schon gearbeitet. Seine Erfahrung mit NEAT: Es mutiert zu schwach und zu ungerichtet. Meistens müssen schon 70 Prozent der Lösung da sein, damit es die 100 schafft.

## 2. Was seit dem Astra-Handover passiert ist

### 2.1 Reihe 05-DP abgeschlossen

Astra hat einen Abschlussbericht ("Selbsterhaltung, Information und Vorsorge", 9 Seiten) und ein Hypothesenblatt zur Erlebnisfrage geschrieben. Beide liegen dem Nutzer als PDF vor. Ich habe den Bericht stichprobenartig gegen die JSON-Dateien geprüft, und alle geprüften Zahlen stimmen. Astra hat zwei Aussagen meines Handovers zu Recht korrigiert:

1. Das Gedächtnis in CM war durch die Kappung bei 20 nicht exakt.
2. Bei M3 zeigte sich eine leicht umgekehrte Richtung statt keiner Abhängigkeit.

Die Reihe gilt als abgeschlossene Modelluntersuchung zur Selbsterhaltung.

### 2.2 Erlebnisfrage: Literatur zum körpernahen Raum (PubMed)

- **Bertoni et al. 2026, Cell Reports Medicine** ([DOI](https://doi.org/10.1016/j.xcrm.2026.102705)), mit Siclari und Serino.
  - Aus dem EEG wird ein Index für den peripersonalen Raum abgeleitet: audio-taktile Reize nah gegen fern, Hoch-Beta, ohne Aufgabe.
  - Bei 15 Gesunden ist der Index im Wachzustand vorhanden. Im NREM ist er bei Traumerleben (DE) höher als ohne Erleben (NE).
  - Zwischen DE und DEWR (Erleben ohne Erinnerung) gibt es keinen Unterschied.
  - Bei 72 Patienten mit Bewusstseinsstörungen sagt der Index die Erholung voraus.
  - Die Daten gibt es nur auf Anfrage.
  - Folge: Die Verbindung "Selbstrepräsentation im körpernahen Raum hängt mit dem Vorhandensein von Erleben zusammen" ist bearbeitet. Ein Neuheitsanspruch dort wäre falsch.
- **Nguyen et al. 2020** ([DOI](https://doi.org/10.1016/j.concog.2020.102978)), n = 31: Nach Meditation verschwindet der P3-Unterschied zwischen nahen und fernen Reizen. Die Autoren deuten das als Schrumpfen.
- **Chiarella et al. 2024** ([DOI](https://doi.org/10.3390/bs14040306)), n = 26: Nach Atemmeditation wird die Grenze unschärfer, ihre Lage bleibt. Die Studie hat keine Kontrollgruppe, und die Wechselwirkung ist nicht signifikant (p = 0,42). Berichte über Grenzauflösung wurden nicht erhoben.
- **Gefundene Lücke:** keine Studie, die das Maß für den körpernahen Raum innerhalb derselben Person mit berichteter Grenzauflösung verbindet.
- **Vorschlag für Version 0.2 des Hypothesenblatts:** zwei Konkurrenten.
  - A: Aufmerksamkeit. Die Messgrößen selbst sind aufmerksamkeitsnah.
  - E: ein gemeinsamer Berichtsfaktor.
- **Modellvorlage:** Das neuronale PPS-Netzmodell von Magosso und Serino ([2010](https://doi.org/10.1162/neco.2009.01-08-694), [2015](https://doi.org/10.3389/fnbeh.2015.00004), [2018](https://doi.org/10.1152/jn.00652.2017)). Damit ließe sich prüfen, ob Aufmerksamkeit und schwächere Integration in der audio-taktilen Aufgabe unterscheidbare Muster erzeugen (Identifizierbarkeit). Diese Richtung ist nicht gestartet.

### 2.3 Richtungsentscheidung

Der Nutzer wollte lieber Modelle bauen. Besprochen wurden:

- **Vorausschauende Wartung:** Das Feld ist voll. Ein Paper von 2026 behandelt fast genau die 05-DP-Struktur ([alphaXiv 2603.04280](https://www.alphaxiv.org/abs/2603.04280)).
- **Evolution statt NEAT.** Vier Hebel gegen das 70-Prozent-Problem:
  - Lernen im Leben (Hinton und Nowlan 1987)
  - indirekte Kodierung
  - angepasste Mutationsverteilung (CMA-ES, evosax)
  - Quality-Diversity und Novelty Search
- **Katalysator rund um ein festes Modell:** Generator, harter Prüfer und wachsende Bibliothek geprüfter Bausteine, wie bei FunSearch, AlphaEvolve und Voyager.
- **RSI:** Bisherige Systeme verbessern das Gerüst um das Modell, nicht das Modell selbst, und zeigen abnehmende Zuwächse. Prüfbar wäre die Krümmung der Verbesserungskurve gegen eine Kontrolle mit gleichem Budget.
- **Die Idee des Nutzers:** Der kleinste Transformer, der sich selbst aufbaut, als Gegenstück zur Mikrobe. Daraus wurde die Frage der aktuellen Reihe: Kommen lernfähige Replikatoren über die Komplexitätsdecke hinaus, an der einfache Programme hängen bleiben?

### 2.4 Literaturstand zu Ursuppen (alphaXiv, Websuche, 18.10.)

| Arbeit | Kern | Bezug |
|---|---|---|
| [Computational Life, 2406.19108](https://www.alphaxiv.org/abs/2406.19108) | Kopierer entstehen spontan aus zufälligen BFF-Programmen. Übergang in etwa 40 % der Läufe innerhalb von 16k Epochen. | Grundlage, nachgebaut |
| [BFF: Simple explanations, 2607.01483](https://www.alphaxiv.org/abs/2607.01483) | Erste Kopierer entstehen durch reine Zufallsmutation mindestens so schnell. Die Wechselwirkung braucht es, damit sie die Suppe übernehmen. | Ursprung ist nicht der interessante Teil |
| [Coevolution of self-replication and function, 2607.09211](https://www.alphaxiv.org/abs/2607.09211) | Z80-Suppe, Kopieren und Polynom-Lösen entstehen gemeinsam. Kompakter Kopierer schafft Platz für Funktion. Nischen mit 5 % Austausch erzeugen von selbst einen Lehrplan und lösen schwere Aufgaben, eine einheitliche Population nicht. | Wichtigste Vergleichsbasis: Die Decke bricht hier schon ohne Lernen |
| [Tapes Together Strong, 2609.10817](https://www.alphaxiv.org/abs/2609.10817) | Z80-Suppe mit Energiebudget, Kooperation stabilisiert sich über Kopplung an Replikation | Energie als Knappheit |
| [Hypernetworks That Evolve Themselves, 2512.16406](https://www.alphaxiv.org/abs/2512.16406) | Mutationsrate vererbt und selektiert. Kopieren und Auswahl sind von außen eingebaut. | Evolvierbarkeit als Merkmal |
| [Self-Replicating NCA, 2609.19902](https://www.alphaxiv.org/abs/2609.19902) | Jedes Pixel trägt ein kleines Netz. Kopieren fest eingebaut, kein Lernen im Leben. | Nachbar |
| Chang und Lipson 2018, Randazzo 2021, [Gabor et al. 2022](https://steffenillium.de/research/extended-self-replication) | Selbstkopierende Netze, Unfruchtbarkeit über Generationen | Kopieren von Gewichten ist teuer |
| [Inherited Learning, 2610.01232](https://www.alphaxiv.org/abs/2610.01232), [EPANNs, 2609.35018](https://www.alphaxiv.org/abs/2609.35018) | Lernen im Leben in künstlichen Ökologien, Fortpflanzung vorgegeben | Nachbar |

In diesen Suchen fand sich keine Arbeit, die lernfähige Einheiten mit selbst entstehendem Kopieren verbindet. Das ist kein Beweis, dass es keine gibt.

Daraus folgt die Designfrage: Bringen lernende Einheiten etwas über das hinaus, was Nischen allein leisten? Die Kontrolle ist dieselbe Nischenstruktur mit nicht lernenden Einheiten. Dazu kommt eine technische Lehre: Kopieren muss billig sein. Als Mittelweg bietet das Substrat einen billigen Kopierbefehl an, und die Einheit muss lernen, ihn auf sich anzuwenden.

### 2.5 BFF-Nachbau mit dem Originalcode

Verwendet wurde cubff (github.com/paradigms-of-intelligence/cubff, Commit f212e84), CPU-Build mit `make CUDA=0`, Sprache `bff_noheads`, Standardparameter: 2^17 Bänder, Mutationsrate 0,024 %, 8.192 Schritte. Ein Lauf ohne Übergang dauert auf 2 Kernen etwa 24 Minuten.

| Seed | Übergang | Selbstreplikatoren laut Detektor |
|---|---|---|
| 1 | keiner | 0 |
| 2 | Epoche 11.585 | 98,7 % (129.358 von 131.072, rund 40.000 Varianten) |
| 3 | keiner | 0 |
| 4 | keiner | 0 |

Seed 5 wurde durch die Zeitgrenze bei Epoche 15.809 abgebrochen und nicht gewertet. Auf Entscheidung des Nutzers endete der Nachbau hier, weil der Übergang gesehen war. B1, B3, B4 und B5 sind erfüllt, B2 ist nicht auswertbar. Die Dateien liegen unter `runs/`.

### 2.6 Stufe 2a: minimaler Lerner in eigener BFF-Suppe (Baldwin-Kalibrierung)

Entscheidungen des Nutzers: ein minimaler Lerner statt eines Transformers, weil hier keine GPU verfügbar ist, und ein Start mit Kopierer statt aus dem Zufall.

**Aufbau** (`stage2/soup.c`, Vorhersagen in `stage2/stufe2a_VORHERSAGE.md`):
- BFF-Interpreter nach der Semantik von `bff_noheads` nachgebaut. Er wurde nicht gegen cubff auf Zufallsbändern gegengeprüft, das ist ein offener Punkt.
- 16.384 Bänder, 512 Schritte.
- Startkopierer: Palindrom `{[.>{]...]{>.[{`, kopiert sich in 1.000 von 1.000 Tests exakt.
- Aufgabe: 20 Zielbits, Allele aus Spiegelbytes mod 3 (0, 1 oder ?).
- Lernen: bis zu L Zufallsversuche pro Epoche mit Gedächtnis, nicht vererbt. Bei L = 0 wird einmal bei Geburt festgelegt.
- Erfolg hebt die Wahrscheinlichkeit, als Initiator zu laufen, von 0,3 auf 1,0.
- Ein Vorlauf mit 10 Bits war zu leicht. Er ist offengelegt und zählt nicht.

**Ergebnisse** (Details in `stage2/stufe2a_ERGEBNIS.md`):
- Bei 20 Zielbits entscheidet Lernen, ob die Lösung überhaupt gefunden wird. Mit L = 64 gelingt das in 3 von 3 Seeds, nach 48 bis 256 Epochen bis 50 % Erfolg. Ohne Lernen gelingt es in 1 von 3 Seeds, nach 448 Epochen. In den anderen beiden nie.
- In der wechselnden Umwelt erholt sich L = 64 nach jedem Zielwechsel im Median nach 48 bis 96 Epochen. Ohne Lernen erholt sich nur Seed 2 (176 Epochen), die anderen erreichen nie 50 %.
- Abgleich: P1, P2, P5 und P6 erfüllt, P4 knapp erfüllt. P3 und P7 widerlegt. Beide Vorhersagen waren schlecht gestellt, weil sie nicht bedacht haben, dass Läufe ohne Lernen ganz scheitern. Dort bleibt q auf Zufallsniveau.
- Post hoc: Bei L = 8 sinkt der Anteil des exakten Startkopierers in 2 Seeds auf 35 bis 44 %, bei weiter über 90 % Erfolg. Vermutlich haben veränderte Kopierer übernommen. Nicht geprüft.
- Einordnung: Das ist der bekannte Baldwin-Effekt von Hinton und Nowlan, nun in einer Suppe, in der das Kopieren selbst ausgeführt wird. Eine Kalibrierung, kein neuer Befund. Die Umgebung zeigt den Effekt sauber, damit ist sie für 2b brauchbar.

## 3. Offen und nächste Schritte

Mit dem Nutzer vereinbart (18.10., 10:28): Stufe 2b ist die Hauptlinie. Der Transformer kommt nur als Machbarkeitstest nebenher. Der Wechsel auf eine GPU, etwa in Colab, erfolgt schon jetzt.

1. **GPU-Umgebung aufsetzen** mit `colab/01_bff_nachbau_gpu.ipynb`. Das Notebook baut cubff mit CUDA, lässt den vollen Nachbau mit 50 Seeds laufen und schreibt Checkpoints und Ergebnisse nach Google Drive. Es kann nach einem Verbindungsabbruch fortsetzen. Die Vorhersagedatei für diesen Lauf wird im Notebook vor dem Start angelegt. Das Notebook ist geschrieben, aber noch nie in Colab gelaufen.
2. **Stufe 2b in cubff einbauen**, nicht in `soup.c`, denn `soup.c` ist reiner CPU-Code. Es geht um die eigentliche Frage. Dazu gehören:
   - Nischen mit seltenem Austausch wie im Z80-Paper
   - Auswahl über die Wahrscheinlichkeit, als Initiator zu laufen
   - eine Aufgabe mit echter Struktur, etwa Polynome oder Folgen statt eines festen Bitmusters
   - ein Lerner, der Struktur lernen kann

   Verglichen wird lernend gegen nicht lernend bei gleicher Nischenstruktur. Gemessen werden die schwerste gelöste Aufgabe und ihr Zeitpunkt. Viele Seeds sind nötig, denn 2a zeigt große Streuung.
3. **Kopierfähigkeit statt exaktem Startcode messen.** Dafür den Detektor von cubff verwenden (siehe den Post-hoc-Punkt bei L = 8).
4. **Interpreter von `soup.c` gegen cubff gegenprüfen**, auf Zufallsbändern. Das ist nur nötig, falls `soup.c` weiter verwendet wird.
5. **Transformer-Machbarkeitstest auf der GPU**, ohne wissenschaftlichen Anspruch. Er prüft zwei Dinge:
   - Kann eine winzige Transformer-Einheit lernen, einen billigen Kopierbefehl auf sich anzuwenden?
   - Kann sie dabei im Kontext etwas über die Umgebung lernen?

   Den echten Transformer-Versuch gibt es erst, wenn 2b einen Lerneffekt zeigt.
6. **Optional:** Hypothesenblatt 0.2 und das PPS-Identifizierbarkeitsmodell (2.2).

Zu colab-mcp (github.com/googlecolab/colab-mcp): Es läuft lokal beim Nutzer über `uvx` und `mcp.json` und verbindet einen lokalen Agenten mit einer Colab-Sitzung im Browser. In der Cloud-Sitzung, aus der dieses Handover stammt, war es nicht nutzbar.

## 4. Paket

- `runs/`: BFF-Nachbau mit `bff_VORHERSAGE.md`, `run_bff.py`, Logs und Ergebnis-JSON. Ohne Checkpoints, weil sie 8 MB pro Stück haben. Der letzte Checkpoint von Seed 2 mit den Replikatoren liegt bei.
- `stage2/`: `soup.c`, `reptest.c`, `analyze.py`, Vorhersagedatei, Ergebnisdatei `stufe2a_ERGEBNIS.md`, `stufe2a_ergebnisse.json`, Pilot- und Hauptläufe als CSV.
- `colab/01_bff_nachbau_gpu.ipynb`: GPU-Notebook (siehe 3.1).
- `vorgaenger/`: Handover an Astra vom 17.10. und dessen Paket mit allen Skripten der Reihe 05-DP.
- `SHA256SUMS.txt`.
- cubff ist nicht enthalten. Neu klonen und den Commit oben auschecken.

Bauen und laufen lassen:

```bash
gcc -O3 -march=native -DK=20 -o soup20 soup.c
./soup20 <seed> <L> <task 0|1> <epochs> 16384 512 out.csv [change_interval flips]
python3 analyze.py   # erwartet res/A_*.csv und res/B_*.csv
```

Es wurden keine Nachrichten an Dritte gesendet und nichts veröffentlicht.
