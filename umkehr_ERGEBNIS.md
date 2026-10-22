# Ergebnis: Lernbarkeit erfolgreicher Ausgangsprogramme und ihrer Umkehrung (Offline)

Vorhersage: umkehr_VORHERSAGE.md, vor der Rechnung geschrieben. Gerechnet am 19.10.2026, 20 Minuten. Rohdaten: umkehr_roh.npz (lokal).
Je 400 Programme, je 200 Leben, 2560 Lernversuche, 4096 Schritte, 80 000 Leben je Gruppe. Klassen der 400 g (und gleich verteilt der c): Beinahe 318, Rest 44, x + 1 voll 23, x 15.

## Treffer (volle 2x-Lösung)
g (Ausgangsprogramme erfolgreicher Lerner): 113 (1,41e-3), 79 Programme mit mindestens einem Treffer.
R(g) (dieselben umgedreht): 88 (1,10e-3), 74 Programme.
c (Vergleich, gleiche Klassen, gleicher Zeitraum): 70 (8,8e-4), 63 Programme.
R(c): 68 (8,5e-4), 51 Programme.
K0 (Softwarekontrollen identisch, P 0,98): eingetroffen. Wiederholung mit denselben Seeds und R(R(g)) liefern für 20 Programme dieselben Ergebnisse wie g.

## Vergleiche (Verhältnis, 95 %-Bootstrap über Programme; g mit R(g) und c mit R(c) als Paar gezogen)
F1 g / c: 1.61 [1.09; 2.44]. Eingetroffen (P 0,35).
F2 R(g) / g: 0.78 [0.53; 1.15]. Nicht eingetroffen (P 0,35). Das Intervall lässt von etwa halbierter bis leicht erhöhter Lernbarkeit alles zu.
F3 R(c) / c: 0.97 [0.67; 1.38]. Eingetroffen (P 0,75).
F4 R(g) unter c: nicht eingetroffen (P 0,45). R(g) / c = 1.26 [0.91; 1.77].

## Ein auffälliges Programm (post hoc)
Zwei der 400 g-Ziehungen haben dieselbe Befehlsfolge an denselben Stellen und unterscheiden sich nur in 1 Füllbyte ohne Wirkung (Klasse Rest, 97 von 128 Bits für 2x). Zusammen lernen sie 2x in 22 von 400 Leben (5,5 %), umgedreht (82 Bits) in keinem einzigen.
Ohne diese beiden Ziehungen: g / c = 1.31 [0.95; 1.80], R(g) / g = 0.97 [0.71; 1.32].
Die Lernbarkeit ist also sehr ungleich verteilt. Wenige Programme lernen 2x um ein Vielfaches häufiger als der Durchschnitt, und bei diesem einen hängt es vollständig an der Ausrichtung.

## Lesart
Die Ausgangsprogramme erfolgreicher Lerner sind im Mittel lernbarer als vergleichbare Programme (Faktor 1,61, Intervall ohne 1). Der Befund hängt aber stark an einem einzigen, sehr lernbaren Programm, das zweimal gezogen wurde. Ohne beide Ziehungen bleibt ein Faktor von 1.31 mit einem Intervall von 0.95 bis 1.80. Der Erfolg der Eltern war also nicht nur Glück des Lernwegs. Wie groß der Anteil des Erbguts ist, lässt das Intervall offen.
Umdrehen senkt die Lernbarkeit im Mittel nicht nachweisbar (0,78; ohne das auffällige Programm 0,97). Bei Vergleichsprogrammen ändert es nichts (0,97). Beim auffälligen Programm löscht das Umdrehen die Lernbarkeit ganz aus.
Für M5 aus dem Mitschnitt heißt das: Die umgedrehten Programme der Erfolgreichen sind offline nicht schlechter lernbar als der Durchschnitt (R(g) / c = 1,26, Intervall mit 1). Dass ihre Kinder in der Suppe seltener lernten (0,79), lässt sich damit nicht durch das Erbgut erklären. Naheliegende Kandidaten sind die Lebensbedingungen der Kinder, etwa kürzere Leben oder dichte Nachbarschaften aus Kopien. Geprüft ist das nicht.
Vorbehalte: ein Lauf, ein Zeitraum, Stichprobe von 400 Programmen. Je Programm gibt es nur wenige Treffer (meist 0 oder 1), die Lernbarkeit einzelner Programme ist deshalb kaum zu schätzen.
