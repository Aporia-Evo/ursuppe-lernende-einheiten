# invasion_VORHERSAGE.md

Geschrieben: 21.10.2026, 10:43 Uhr (Europe/Berlin), vor dem Lauf. Anlass: kombi_ERGEBNIS.md.

## Frage

Haben die konstruierten Kombinationsprogramme in der Suppe einen Auslesevorteil gegenüber ihrem Eltern-N, wenn beide unter gleichen Bedingungen eingesetzt werden?

Gemessen wird ein Vorteil bei hoher Anfangshäufigkeit, also eine Auslese, keine Etablierung aus wenigen Exemplaren. Ob eine seltene Variante sich durchsetzen würde, beantwortet dieser Test nicht. Ein Ausbleiben des Vorteils legt seine Ursache nicht fest.

## Programme

- C768: {[.>{]+··+··················.,}··},.··················+··+]{>.[{, Eltern-N N768: {[.>{]···+··················.,}··},.··················+···]{>.[{
- C277: {[.>{]···}·+·····+················+,················+·}···]{>.[{, Eltern-N N277: {[.>{]···}·+·······················,················+·}···]{>.[{
- Gewählt nach kombi_ERGEBNIS.md: C768 hat die meisten 2x-Treffer, C277 ist der einzige Kandidat mit genetischer x + 1-Leistung bei Geburt. Die Wahl ist damit nicht zufällig, das ist offengelegt.
- Ihre Gerüste kommen im Seed-2-Lauf bei Epoche 2048 nicht vor. So lassen sie sich verfolgen.

## Lauf

- Ausgang: A Seed 2, Checkpoint 2048 (hub/A_s2).
- Je Arm werden 4096 feste Plätze der 2x-Nische (ein Viertel, numpy default_rng(1234)) mit dem Programm überschrieben. Die Plätze sind in allen Armen gleich.
- Arme: C768, N768, C277, N277.
- Wiederholungen: Die Fortsetzung läuft mit den Zufalls-Seeds 2, 102 und 202. Gepaart werden C und N mit gleichem Seed. Das ergibt 12 Läufe.
- soup2b_lern.py unverändert mit --resume, Epochen 2048 bis 2560, learn 256, log_every 64, ck_every 64, sonst wie lern256_A_L256. Beim Fortsetzen beginnen alle Arbeitskopien neu, das gilt für alle Arme gleich.
- Gerechnet wird auf dem Hub, je 4 Läufe gleichzeitig mit 4 Threads, mit Wachhalter.

## Messgrößen

- Häufigkeit der eingesetzten Familie (gleiches kanonisches Gerüst) je Nische an den Checkpoints 2112 bis 2560.
- Bestand gelernter 2x-Lösungen in der 2x-Nische (full_pheno_frac der Nische 2 im task_log).
- Hauptgröße: Unterschied der Häufigkeit in der 2x-Nische bei 2560 zwischen dem C-Arm und dem gepaarten N-Arm.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| I1 | Der mittlere Bestand gelernter 2x-Lösungen in der 2x-Nische (Logpunkte 2112 bis 2560) ist im C-Arm höher als im gepaarten N-Arm, in allen 6 Paaren. | 0,85 |
| I2 | Die Häufigkeit der eingesetzten Familie in der 2x-Nische bei 2560 ist im C-Arm höher als im gepaarten N-Arm, in allen 6 Paaren. | 0,35 |
| I3 | Der mittlere Unterschied (C minus N) dieser Häufigkeit bei 2560 beträgt mindestens 0,05. | 0,25 |
| I4 | In mindestens der Hälfte der 12 Läufe liegt die Häufigkeit der eingesetzten Familie in der 2x-Nische bei 2560 unter 0,25. | 0,50 |

Begründung für das niedrige P bei I2 und I3: Nur ein bis zwei Prozent der Leben lernen 2x. Der Vorteil verteilt sich deshalb auf wenige Individuen und ist je Kopf klein.

## Kosten

12 Läufe × 512 Epochen. Bei etwa 6,8 s je Epoche mit 4 Threads und 4 Läufen gleichzeitig sind das 3 Durchgänge zu etwa 1 Stunde, insgesamt etwa 3 bis 3,5 Stunden. Die Häufigkeiten werden auf dem Hub ausgezählt, heruntergeladen werden nur die Zählungen und die Logs.

## Nachtrag (21.10.2026, 10:53 Uhr, nach Review, Läufe laufen, keine Ergebnisse gesehen)

Die Auswahl C768 und C277 stand vor dem Lauf fest. Sie entspricht dem Vorschlag im Review: 277 und ein Kandidat, der in beiden Ausrichtungen früh gut lernt. C768 hat umgedreht dieselbe 2x-Rate (89 gegen 89 Treffer) und besteht x + 1 nach 256 Versuchen mit 0,983 wie vorwärts. Bei 277 ist seit kombi_ERGEBNIS.md Fassung 2 bekannt, dass er umgedreht die genetische x + 1-Leistung verliert.

Zusätzlich festgelegt, vor Sicht der Ergebnisse:

1. Linie und Baustein. Im C-Arm gilt als Linie die Summe aus Bändern mit dem Gerüst des Kandidaten und Bändern mit dem Gerüst seines Eltern-N. Das zweite Gerüst entsteht, wenn eine Mutation die eingesetzten '+' entfernt. Der Anteil mit erhaltenem Baustein ist C / (C + N-Gerüst). Die Zählung erfasst beide Gerüste in allen Läufen bereits, kanonisch über die Ausrichtung, also mit umgedrehten Nachkommen.
2. Erhaltene Fähigkeit. Der Bestand gelernter 2x-Lösungen in der 2x-Nische (I1) dient als Maß dafür, ob die Linie ihre Fähigkeit in der Suppe tatsächlich nutzt.
3. Lernkurve für 2x, offline. Für C768, C277, beide Eltern-N und alle umgedrehten Fassungen: Anteil der Leben mit voller 2x-Lösung nach 256, 512, 1024 und 2560 Versuchen, je 4096 Leben, lifetimes2, Seed 8086. Gerechnet wird erst nach OK des Nutzers.

| Nr | Vorhersage | P |
|---|---|---|
| I5 | In allen 6 C-Läufen liegt der Anteil mit erhaltenem Baustein bei 2560 über 0,9. | 0,70 |
| I6 | Bei C768 entfällt mindestens ein Drittel der Treffer nach 2560 Versuchen auf die ersten 1024 Versuche. | 0,40 |
