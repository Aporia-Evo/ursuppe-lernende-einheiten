# Ergebnis: gepaarter Offline-Lerntest, Schrittgrenze 512 gegen 4096

Vorhersage: grenze_VORHERSAGE.md, vor der Rechnung geschrieben. Gerechnet am 19.10.2026, 17 Minuten. Rohdaten: grenze_roh.npz (lokal) und grenze_treffer.csv. Abbildung: grenze_raten.png (offene Dreiecke = 0 Treffer, eingezeichnet bei der halben Nachweisgrenze).

## Treffer (volle 2x-Lösung) bei S = 40 / 160 / 640 / 2560 / 10240 Lernschritten
(A2x) Erbgut der 2x-Nische von Lauf A, 49152 Leben:
  Grenze 512: 0 / 0 / 0 / 4 / 70
  Grenze 4096: 0 / 1 / 11 / 52 / 173
(a) x + 1-Programme aus dem Langlauf, 10000 Leben: 512: 0 / 0 / 0 / 2 / 18. 4096: 0 / 0 / 2 / 6 / 25.
(c) Kontrolle [->+a<], 2000 Leben: 512: 4 / 4 / 4 / 4 / 8. 4096: 4 / 4 / 4 / 4 / 5.
Rate (A2x) bei S = 2560: 8,1e-5 mit 512, 1,06e-3 mit 4096. Bei S = 10240: 1,4e-3 mit 512, 3,5e-3 mit 4096.
Gepaart (A2x, S = 10240): 166 Leben treffen nur mit 4096, 63 nur mit 512, 7 in beiden Bedingungen.

## Prüfung der Trefferprogramme unter beiden Grenzen
Gelernt mit 4096 (A2x, 173 Treffer): unter 4096 alle richtig und regulär beendet. Unter 512 haben nur 11 alle 16 Ausgaben richtig, regulär beendet keines. Schritte bis zum Ende: Median 926, höchstens 1010.
Gelernt mit 512 (A2x, 70 Treffer): unter 512 alle richtig, davon 23 regulär beendet. Die übrigen 47 erreichen die Grenze von 512, bevor sie regulär enden, ihre Ausgabe ist zu diesem Zeitpunkt aber schon richtig. Unter 4096 alle richtig und regulär beendet, Median 534 Schritte.
(a) zeigt dasselbe Muster: gelernt mit 4096 sind unter 512 nur 1 von 25 richtig.

## Vorhersagen
R0 (Wiederholung der alten Zahlen, P 0,97): eingetroffen, a 0, 0, 0, 2 und c 4, 4, 4, 4.
E1 (A2x mehr Treffer mit 4096, P 0,45): eingetroffen, 173 gegen 70.
E2 (ein Trefferprogramm aus 4096 scheitert unter 512, P 0,35): eingetroffen, 162 von 173.
E3 (mindestens 5 Treffer, P 0,40): eingetroffen, 173.
E4 (a mit S = 10240 mehr als mit 2560, P 0,80): eingetroffen in beiden Bedingungen.
E5 (keine Treffer, P 0,35): nicht eingetroffen.

## Lesart (Fassung 2, nach Review am 19.10.2026 korrigiert)
Die Grenze beeinflusst vor allem die Erfolgsmessung. Fast alle mit 4096 gelernten Lösungen brauchen 600 bis 1000 Schritte und gelten unter 512 als falsch. Sie beeinflusst auch den Suchweg, denn die gepaarten Leben treffen meist nur in einer Bedingung.
Richtige Ausgabe und reguläres Ende sind getrennte Kennzahlen. Alle 70 unter 512 gelernten Lösungen sind auch unter 4096 richtig und enden dort regulär (Median 534 Schritte). Sie sind also keine Zufallstreffer zum Abbruchzeitpunkt. Ob sich ihre Ausgabe zwischen Schritt 512 und dem Ende zwischenzeitlich ändert, ist nicht geprüft.
Mit 4096 Schritten wie in der Suppe liegt die Rate bei S = 2560 bei etwa 1e-3 je Leben. Das ist die Größenordnung, die nötig wäre, um bei rund 1600 neuen Leben je Epoche und einer Haltedauer von etwa 10 Epochen rund 16 Träger zu halten. Damit ist ein wichtiger Einwand ausgeräumt: Suppe und Offline-Test widersprechen sich nicht mehr. Erklärt sind die Träger damit noch nicht. Lernbudget, Lebensdauer und Haltedauer in der Suppe sind nicht gemessen, und der Entstehungsweg in der Suppe ist nicht rekonstruiert.
Folge für frühere Befunde: Die Nulltreffer in lernbarkeit_ERGEBNIS.md (b) und die unentscheidbaren Z1 und Z2 in lern256_ERGEBNIS.md beruhen auf der Grenze von 512. Auch der Talscan in tal_ERGEBNIS.md lief mit 512 Schritten, seine Aussage gilt nur für diese Grenze.

## Korrekturhinweis
Fassung 1 sagte, der Lerner finde mit 512 Programme, die "nur durch den Abbruch richtig" sind, und die Abweichung sei "plausibel erklärt". Beides war stärker, als die Daten tragen. Fassung 1 bleibt als frühere Artefaktversion erhalten.
