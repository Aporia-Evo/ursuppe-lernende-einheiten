# kombi_ERGEBNIS.md

Vorhersage: kombi_VORHERSAGE.md, geschrieben am 21.10.2026 um 09:58 Uhr vor der Rechnung. Gerechnet lokal am 21.10.2026 zwischen 10:03 und 10:28 Uhr. Rohdaten: seeds\kombi\phase1.npz, seeds\kombi\phase2.json. Tabelle: kombi_tabelle.csv.

## Konstruktion und Erkundung (Phase 1)

- Von 2048 möglichen Paarungen waren 1211 ungültig, weil N an mindestens einer Zielstelle schon ein Befehlsbyte trägt. Gültig waren 837 Kandidaten.
- x + 1 ohne Lernen (0 Versuche): Kandidaten im Mittel 0.016, Eltern-N 0.793. Die eingesetzten '+' zerstören fast immer die genetische x + 1-Leistung von N.
- x + 1 nach 256 Versuchen: Kandidaten im Mittel 0.972, Eltern-N 0.986. Nur 23 von 837 (2,7 Prozent) verlieren mehr als 0,05. Das Lernen stellt die Leistung bis zur ersten echten Prüfung fast vollständig wieder her.
- 2x: 380 Kandidaten mit mindestens einem Treffer in 64 Leben, zusammen 539 Treffer in 53568 Leben (1,0 Prozent).
- Ausgewählt nach der Regel: 12 Kandidaten. Darunter sind 8 verschiedene Programme, weil verschiedene F-Eltern dieselben Stellen liefern können.

## Bestätigung (Phase 2, frische Zufallsfolgen)

Je Fassung: 2048 Leben für x + 1, 4096 Leben für 2x (2560 Versuche), 64 Kopierversuche.

| Kandidat | Seed | Stellen | x + 1 bei 0: K / N | x + 1 bei 256: K / N | 2x-Treffer K / N / F | untere Grenze K/N | 2x umgedreht | x + 1 bei 256 umgedreht | exakte Kopien |
|---|---|---|---|---|---|---|---|---|---|
| 7 | 3 | gespiegelt | 0.00 / 0.81 | 0.986 / 0.994 | 39 / 0 / 15 | 15.0 | 39 | 0.986 | 1.00 |
| 495 | 5 | gleich | 0.00 / 0.81 | 0.982 / 0.996 | 83 / 5 / 36 | 7.4 | 39 | 0.984 | 1.00 |
| 768 | 5 | gespiegelt | 0.00 / 0.81 | 0.983 / 0.996 | 89 / 5 / 15 | 7.9 | 89 | 0.983 | 1.00 |
| 652 | 5 | gleich | 0.00 / 0.81 | 0.984 / 0.996 | 82 / 5 / 25 | 7.2 | 65 | 0.982 | 1.00 |
| 277 | 4 | gleich | 0.81 / 0.81 | 0.995 / 0.994 | 28 / 2 / 79 | 4.0 | 22 | 0.900 | 1.00 |
| 111 | 3 | gespiegelt | 0.00 / 0.81 | 0.980 / 0.994 | 35 / 0 / 15 | 13.4 | 35 | 0.980 | 1.00 |
| 317 | 4 | gespiegelt | 0.00 / 0.81 | 0.979 / 0.994 | 33 / 2 / 37 | 4.9 | 32 | 0.980 | 1.00 |
| 331 | 4 | gleich | 0.00 / 0.81 | 0.980 / 0.995 | 31 / 3 / 37 | 3.6 | 31 | 0.981 | 1.00 |

Die 12 ausgewählten Kandidaten sind 8 verschiedene Programme. Mehrfach ausgewählte Programme liefern nur zusätzliche Messungen, keine weiteren unabhängigen Lösungen. Gezählt wird deshalb nach Programmen: Alle 8 erfüllen die drei Bedingungen.

- x + 1 nach 256 Versuchen: Sie liegen 0,0004 über bis 0,015 unter ihrem Eltern-N. Die untere 95-Prozent-Grenze dieses Unterschieds liegt zwischen −0,004 und −0,022. Sie ist konservativ geschätzt, mit der größtmöglichen Streuung eines Werts zwischen 0 und 1 bei gegebenem Mittel, und 2048 Leben je Fassung. Damit liegen alle 8 innerhalb der Toleranz von 0,05.
- 2x: Die untere Intervallgrenze des Verhältnisses zu N liegt zwischen 3,6 und 15,4.
- Kopieren: Alle liefern in 64 von 64 Wechselwirkungen mit zufälligen Partnerbändern eine exakte Kopie, ihre Eltern-N ebenfalls. Das zeigt Funktionsfähigkeit unter diesen Prüfbedingungen. Ob sie zwischen den tatsächlichen Bewohnern der Suppe genauso erfolgreich kopieren wie N, zeigt es nicht.

Programme (Befehlsbytes, Füllbytes als ·):
- 7 (Seed 3): {[.>{]+}+··········,························,··········+}+]{>.[{
- 495 (Seed 5): {[.>{]+··+··················.,}··},.······+···········+···]{>.[{
- 768 (Seed 5): {[.>{]+··+··················.,}··},.··················+··+]{>.[{
- 652 (Seed 5): {[.>{]···++·················.,}··},.··············+···+···]{>.[{
- 277 (Seed 4): {[.>{]···}·+·····+················+,················+·}···]{>.[{
- 111 (Seed 3): {[.>{]·}++·········,························,·········++}·]{>.[{
- 317 (Seed 4): {[.>{]···}·+·······+········,···············+·······+·}···]{>.[{
- 331 (Seed 4): {[.>{]·····+·······+··········}····,········+·······+·}···]{>.[{

## Abgleich

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| K1 | mindestens 25 Prozent der Kandidaten verlieren bei x + 1 mehr als 0,05 | 0,70 | nicht erfüllt, 2,7 Prozent (nach 256 Versuchen). Ohne Lernen verlieren dagegen fast alle |
| K2 | mindestens ein geeigneter Kandidat | 0,30 | erfüllt, alle 8 verschiedenen Programme (12 ausgewählte Kandidaten) |
| K3 | der beste geeignete Kandidat erreicht mindestens die halbe 2x-Rate seines Eltern-F | 0,40 | erfüllt, 89 gegen 15 Treffer, also fast sechsmal so viel |
| K4 | bei mindestens der Hälfte fällt die 2x-Rate umgedreht unter die Hälfte | 0,50 | nicht erfüllt, nur bei 1 von 8 Programmen (Kandidat 495: 39 gegen 83, Verhältnis 0,47 [0,32; 0,68]). Bei den anderen liegt das Verhältnis zwischen 0,79 und 1,00 mit Intervallen, die 1 einschließen |

## Lesart

Mit dieser Konstruktionsregel gibt es kopierfähige Kandidaten, die x + 1 bis zur ersten echten Prüfung fast so gut beherrschen wie N und 2x um ein Vielfaches häufiger lernen. Sie lernen 2x in 0,7 bis 2,2 Prozent der Leben, ihr Eltern-N in 0 bis 0,12 Prozent und ihr Eltern-F in 0,4 bis 1,9 Prozent. 5 der 8 verschiedenen Programme übertreffen dabei sogar ihr Eltern-F.

Der Preis ist die genetische Leistung bei Geburt. 11 der 12 ausgewählten Kandidaten (7 der 8 verschiedenen Programme) bestehen x + 1 ohne Lernen gar nicht mehr. N bestand mit 0,81. Nach dem Code zählt für die Prüfung nur der Stand nach 256 Versuchen, und dort ist der Verlust klein. Nur Kandidat 277 behält die genetische Leistung (0,81 ohne Lernen) und lernt 2x trotzdem 14-mal so oft wie sein Eltern-N. Er ist der einzige Kandidat, der beide Vorteile im Erbgut verbindet, aber nur in einer Ausrichtung. Umgedreht besteht er x + 1 ohne Lernen gar nicht (0,00 statt 0,81) und nach 256 Versuchen nur mit 0,90 statt 0,995. Weil die Nachkommen meist das umgedrehte Programm tragen, wechselt eine Linie von 277 also zwischen einer Fassung mit und einer ohne genetische x + 1-Leistung.

Zur Ausrichtung bei 2x: Nur bei Kandidat 495 ist die 2x-Rate umgedreht klar kleiner. Bei den übrigen 7 Programmen ist kein Unterschied nachgewiesen, die Intervalle des Verhältnisses reichen aber etwa von 0,45 bis 1,65. Gleichwertigkeit beider Ausrichtungen ist damit nicht gezeigt.

Nicht gezeigt:

- Dass solche Programme in der Suppe von selbst entstehen oder sich halten. Dafür wäre ein Einwanderungstest nötig, mit eigener Planung. Ein Scheitern dort würde seine Ursache nicht festlegen.
- Warum gerade diese Kombinationen 2x besser lernen als F.
- Ob der kleine Verlust bei x + 1 nach 256 Versuchen (bis 0,015) in der Suppe ins Gewicht fällt. Der Verlust der genetischen Leistung bei Geburt spielt nach dem Code für die Prüfung keine Rolle, er kann aber über die umgedrehten Nachkommen und ihre eigene Lerngeschwindigkeit wirken.
- Die Auswahl in Phase 1 bevorzugt Kandidaten mit vielen 2x-Treffern. Die Bestätigung mit frischen Zufallsfolgen zeigt, dass ihr Vorteil nicht vom Zufall der Erkundung stammt. Die 12 sind aber keine repräsentative Stichprobe aller Kombinationen.
- Wann im Leben die 2x-Treffer entstehen. Gemessen ist nur der Stand nach 2560 Versuchen, das sind 10 Lebensepochen. Ein Band in der 2x-Nische lebt typisch etwa 5 Epochen. Der Zeitpunkt des ersten Treffers wurde in Phase 2 nicht gespeichert.

## Korrekturhinweis (Fassung 2, 21.10.2026, nach Review)

Fassung 1 zählte „12 von 12“ geeignete Kandidaten. Es sind 8 verschiedene Programme, gezählt wird jetzt nach Programmen. Fassung 1 schrieb, Kandidat 277 falle umgedreht auf 0,90. Das verglich zwei verschiedene Kennzahlen. Richtig ist: Umgedreht besteht er ohne Lernen mit 0,00 statt 0,81 und nach 256 Versuchen mit 0,90 statt 0,995. Fassung 1 schrieb, die Lernbarkeit hänge fast nie an der Ausrichtung. Gezeigt ist nur, dass bei 7 von 8 Programmen kein Unterschied nachgewiesen ist. Neu sind konservative Intervalle für den x + 1-Unterschied und die Einschränkung der Kopierprüfung auf zufällige Partnerbänder. Fassung 1 bleibt als frühere Artefaktversion erhalten.
