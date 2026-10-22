# Wiederholung L = 0 gegen L = 4 auf x + 1: Ergebnis (18.10.2026, 22:45 Uhr)

Vorhersagen in wiederholung_L0_L4_VORHERSAGE.md. Läufe mit soup2b_lern.py, 2 Nischen (x, x + 1) zu 128 x 128, Seeds 1 bis 5, je 4096 Epochen, 7 Kerne, parallel zum Langlauf auf 5 Kernen. Alle 10 Läufe ohne Abbruch.

| Seed | x + 1 gelöst ab Epoche, L = 0 | L = 4 | Sekunden bis gelöst, L = 0 | L = 4 | voll richtig am Ende, Kopie (Band), L = 4 |
|---|---|---|---|---|---|
| 1 | 1152 | 512 | 52 | 109 | 91.9 % (91.1 %) |
| 2 | 960 | 576 | 49 | 163 | 92.6 % (91.8 %) |
| 3 | 896 | 576 | 39 | 186 | 93.0 % (92.2 %) |
| 4 | nicht bis 4096 | 768 | über 265 (nicht gelöst) | 261 | 91.5 % (89.9 %) |
| 5 | 1856 | 576 | 93 | 149 | 93.1 % (92.3 %) |

## Abgleich mit den Vorhersagen

- R1 (L = 4 früher in mindestens 4 von 5, P = 0,75): erfüllt, 5 von 5. Vorzeichentest einseitig p = 0,031. Seed 4 zählt nach der Vorab-Regel, weil L = 0 dort bis 4096 nicht löst.
- R2 (Medianverhältnis mindestens 1,5, P = 0,60): erfüllt, 1,96 (2,25 / 1,67 / 1,56 / 3,22 in den 4 Seeds, in denen beide lösen).
- R3 (L = 0 löst in mindestens 4 von 5, P = 0,60): erfüllt, 4 von 5. In Seed 4 bestehen am Ende 76 % den Test, voll richtig sind 0,5 %. Das ist dieselbe Fast-Lösung wie im Validierungslauf (bei x = 0 Ausgabe 0).
- R4 (bei L = 4 Band mindestens halb so oft voll richtig wie die Kopie, in mindestens 4 von 5, P = 0,60): erfüllt, 5 von 5. Kein starker Verdeckungseffekt bei L = 4.

## Nachträglich (post hoc): gleiche Rechenzeit

Gezählt in Sekunden Rechenzeit bis zur Lösung von x + 1 (aus der Zeit je Epoche im Log, ohne den Start), ist L = 0 in 4 von 5 Seeds schneller. Nur in Seed 4 liegt L = 4 knapp vorn (261 s gegen über 265 s ohne Lösung). Vor der Lösung kostet das Lernen ein Vielfaches einer Epoche ohne Lernen. Ohne Lernen erreicht man in derselben Zeit mehr als genug zusätzliche Epochen.

Einordnung: Gemessen in Epochen, also in Generationen der Suppe, beschleunigt Lernen die Evolution deutlich und belastbar über 5 Seeds. Das ist der Baldwin-Effekt in einer Suppe ohne Fitnessfunktion, in der das Kopieren selbst ausgeführt wird. Als Suchverfahren ist es hier aber kein Gewinn: Bei gleicher Rechenzeit ist mehr Evolution ohne Lernen schneller. Biologisch entspricht das den Lernkosten bei Mayley (1997). Die Zeitmessung lief auf einem geteilten Rechner (Langlauf parallel), die Belastung war für beide Bedingungen ähnlich, aber nicht kontrolliert.

Abbildung: wiederholung_L0_L4.png.
