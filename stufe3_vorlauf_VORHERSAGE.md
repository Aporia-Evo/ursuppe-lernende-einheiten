# stufe3_vorlauf_VORHERSAGE.md

Geschrieben 21.10.2026 17:50, vor dem Vorlauf. Grundlage: stufe3_ENTWURF.md Fassung 3, Abschnitt 8 Punkt 5. Software geprüft in stufe3_vor_ERGEBNIS.md.

## Zweck

Der Vorlauf ist offengelegt und wird nicht gewertet. Er klärt drei Dinge:
- ob die Schleifennischen überhaupt ein Auslesesignal bekommen,
- welche Wechselzeit T für die Hauptläufe genommen wird, nur anhand der Trainingsaufgaben,
- wie teuer die Läufe sind.

Die ungesehenen Aufgaben 3x + 1, 4x + 1 und 5x + 3 werden nicht gemessen, auch nicht an den Checkpoints des Vorlaufs.

## Läufe

Alle mit soup3.py, 5 Nischen zu 128 × 128, 1024 Epochen, Protokoll alle 8 Epochen, Checkpoint alle 256, Selbstkopietest alle 512. Sonst Voreinstellungen wie Stufe 2b: cnp 0,05, Schrittgrenze 4096, p_succ 1,0, p_base 0,3.

| Lauf | Lernen | Stufen der Nischen 0 bis 4 | Wechsel |
|---|---|---|---|
| W32 | L = 256 | 0, 1, dann rotierend 2, 8, 9 | T = 32 |
| W256 | L = 256 | 0, 1, dann rotierend 2, 8, 9 | T = 256 |
| AF | L = 256 | 0, 1, 2, 8, 9 fest | keiner |
| BF | L = 0 | 0, 1, 2, 8, 9 fest | keiner |

Seed 101 für alle. Abweichung vom Entwurf, der Seed 1 nennt: So bleiben die Seeds der Hauptläufe unberührt. Ein Vorlauf mit Seed 1 wäre in AF und BF bitgleich zu den ersten 1024 Epochen der Hauptläufe.

Ort: lokal, weil der Hub offline ist. W32, W256 und AF laufen gleichzeitig mit je 4 Threads, BF mit 2 Threads.

## Kennzahlen

- Bestehen je Nische: pass_frac, also der Anteil, der die Prüfung mit drei Eingaben besteht. Das ist das Signal, das die Auslese tatsächlich sieht. Daneben full_pheno_frac und full_geno_frac.
- Fenster: Epochen 512 bis 1024.
- Wechselereignis: Beginn einer Phase in einer Schleifennische im Fenster, bei Epoche s mit 512 ≤ s < 1024. Bei T = 32 sind das 16 je Nische, also 48. Bei T = 256 sind es 2 je Nische (512 und 768), also 6.
  - früh = pass_frac im Protokoll bei Epoche s, nach einer Epoche mit der neuen Aufgabe;
  - spät = Mittel von pass_frac über die Protokolle der zweiten Phasenhälfte.

## Entscheidungsregel

1. Signal. Erfüllt, wenn in AF mindestens 2 der 3 Schleifennischen im Fenster einen mittleren pass_frac von mindestens 0,001 haben. Das sind etwa 16 Bänder je Nische, also halb so viel wie die 2x-Nische in Stufe 2b mit Lernen. Nicht erfüllt heißt „zu wenig Signal“: keine Hauptläufe, der Entwurf wird überarbeitet, etwa mit mehr Lernversuchen oder abgestuftem Einstieg.
2. Eignung von T, nur wenn das Signal erfüllt ist. T ist geeignet, wenn beides gilt:
   - In mindestens zwei Dritteln der Wechselereignisse ist spät größer als früh. Das heißt, nach dem Wechsel entsteht innerhalb der Phase eine messbare Leistungsänderung.
   - Das Mittel von spät über alle Ereignisse ist mindestens halb so groß wie das Mittel der gleichen Aufgaben in AF im Fenster. Das heißt, der Wechsel lässt das Signal nicht zusammenbrechen.
3. Wahl.
   - Ist nur ein T geeignet, wird es genommen.
   - Sind beide geeignet, wird das T mit dem höheren mittleren pass_frac der drei Schleifennischen über alle Protokolle im Fenster genommen, also das mit mehr Auslesesignal für die Trainingsaufgaben. Liegen beide weniger als den Faktor 1,2 auseinander, wird T = 32 genommen, weil es in 4096 Epochen 128 statt 16 Wechsel gibt.
   - Ist keines geeignet, heißt das „zu wenig Signal unter Wechsel“: keine Hauptläufe, Überarbeitung.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| H1 | Signal nach Regel 1 erfüllt | 0,60 |
| H2 | BF: pass_frac in allen drei Schleifennischen in allen Protokollen ab Epoche 8 gleich 0 | 0,85 |
| H3 | AF: mittlerer pass_frac im Fenster für 2x, 3x und 2x + 1 jeweils unter 0,005 | 0,85 |
| H4 | W32 nach Regel 2 geeignet, falls Signal | 0,60 |
| H5 | W256 nach Regel 2 geeignet, falls Signal | 0,60 |
| H6 | Laufzeit der Läufe mit Lernen bei 4 Threads parallel: 6 bis 15 s je Epoche im Mittel über das Fenster | 0,70 |

Zur Einordnung: In Stufe 2b lag pass_frac der 2x-Nische mit Lernen bei 0,0021 bis 0,0025 (Epochen 256 bis 1024, Seeds 2 bis 5) und ohne Lernen bei 0. 3x halte ich für schwerer lernbar als 2x. 2x + 1 könnte leichter sein, weil Abkömmlinge der x + 1-Löser schon den Versatz mitbringen. Das ist eine Vermutung.

## Nicht Teil des Vorlaufs

B-wechsel und ungesehene Aufgaben. Die Einstiegsnischen werden nur beschrieben.

## Bei Abbruch oder Fehler

Abgebrochene oder fehlerhafte Läufe bleiben erhalten und werden dokumentiert. Die Parameter werden nicht nachträglich geändert.
