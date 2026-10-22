# Ergebnis: Das besonders lernbare Programm aus dem Umkehrtest (Offline)

Vorhersage: ausreisser_VORHERSAGE.md, vor der Rechnung geschrieben. Gerechnet am 19.10.2026, knapp 2 Minuten. Rohdaten: ausreisser_roh.npz (lokal).
Je Programm 5000 Leben, neue Seeds, 2560 Lernversuche, 4096 Schritte. P und R(P) bekamen dieselben Seeds, ohne gespiegelte Positionen.
P1 = {[.>{]··+·········+·.}·········<···,······}··+·····]·······{>.[{
R(P1) = {[.>{·······]·····+··}······,···<·········}.·+·········+··]{>.[{
P2 unterscheidet sich von P1 in einem Füllbyte. Alle vier haben bei 2x ohne Lernen 97 bzw. 82 von 128 Bits.

## Trefferquoten
P1: 317 von 5000 (6.3%). P2: 294 von 5000 (5.9%).
R(P1): 3 von 5000. R(P2): 4 von 5000.
Lernschritt bis zum Treffer, Median: P1 876, P2 775.
Zum Vergleich: Das durchschnittliche Erbgut der 2x-Nische lernt mit denselben Einstellungen in etwa 0,1 % der Leben.
O1 (P1 und P2 je 3 % bis 9 %, P 0,75): eingetroffen. O2 (R(P1) und R(P2) je unter 0,5 %, P 0,80): eingetroffen, 0,06 % und 0,08 %.

## Lösungswege
Minimale Änderungsmengen: Geänderte Bytes werden der Reihe nach von links zurückgesetzt, wenn die Lösung danach noch 2x löst. Das Ergebnis hängt von dieser Reihenfolge ab und ist eine minimale, nicht unbedingt die kleinste Menge.
P1: 317 Lösungen mit 277 verschiedenen Mengen, meist 5 bis 9 geänderte Bytes, nur 2 mit 3 Bytes. P2 sieht fast gleich aus (294 Lösungen, 268 Mengen).
O3 (mindestens 50 % dieselbe Menge, P 0,40): nicht eingetroffen, die häufigste Menge kommt 4-mal vor. O4 (mindestens 80 % mit höchstens 3 Bytes, P 0,50): nicht eingetroffen.
Häufigste Einzeländerungen bei P1: Position 5 ] zu Füllbyte (98 % der Mengen), 45 + zu Füllbyte (77 %), 35 , zu Füllbyte (64 %), 42 } zu Füllbyte (51 %), danach 21, 2, 4, 31 und 20 (29 % bis 43 %). Alle Mengen enthalten genau ein neues -, an wechselnden Stellen (am häufigsten 2, 32, 36, 35 und 42).

## Mechanismus (aus den Änderungen und der Klammerstruktur abgeleitet)
In P1 schließt die ] an Position 5 die kleine Kopierschleife [.>{]. Fällt sie weg, paart sich die [ an Position 1 mit der ] an Position 51. Der Körper dieser großen Schleife lautet ohne Füllbytes [.>{++.}<,}+]. Er enthält schon in der passenden Reihenfolge "Kopf auf die Ausgabe (>), zweimal plus (++), Kopf zurück (<)". Es fehlt ein - für den Zähler auf der Eingabe, und störende Befehle wie das + an Position 45, das , an 35 und die } an 42 müssen weg. Weil das - an vielen Stellen stehen kann und verschiedene störende Befehle entfernt werden können, gibt es viele gleichwertige Wege mit gemeinsamem Kern.
Im umgedrehten Programm R(P1) lautet der entsprechende Schleifenkörper [.>{+},<}.++]. Dort fällt nur ein + auf die Ausgabe, die beiden anderen treffen nach dem < die Eingabe. Das fertige Bauteil fehlt, deshalb lernt R(P1) 2x kaum.
Lesart: Die hohe Lernbarkeit dieses Programms kommt von einem vorhandenen, fast fertigen Verdopplungsbauteil, das eine einzige Löschung freilegt. Es ist an die Ausrichtung gebunden. Das ist ein konkreter Fall dafür, dass Lernbarkeit eine Eigenschaft des Erbguts sein kann. Beim Kopieren geht sie in der nächsten Generation verloren und kehrt in der übernächsten zurück.
Vorbehalte: ein Programm und seine Variante mit einem anderen Füllbyte. Wie häufig solche Bauteile in der Population sind, zeigt diese Rechnung nicht. Der Mechanismus ist aus den Änderungen und der Klammerstruktur abgeleitet und nicht durch gezielte Einzeleingriffe geprüft.

## Korrektur (Fassung 2, 20.10.2026)
Die Änderungsmengen oben stammen aus einem einzelnen Durchlauf des Zurücksetzens von links. Der erreicht nicht immer einen Fixpunkt (siehe funktion_ERGEBNIS.md). Neu gerechnet bis zum Fixpunkt ("nicht weiter einzeln reduzierbar", nicht unbedingt kleinste Menge):
P1: 317 Lösungen, 261 verschiedene Mengen, häufigste Menge 5-mal, höchstens 3 Bytes bei 3.5%. ] an Position 5 gelöscht in 97.8%, neues - in 100 %, neue ] in 26%.
P2: 294 Lösungen, 254 verschiedene Mengen, höchstens 3 Bytes bei 2.4%.
O3 und O4 bleiben nicht eingetroffen. Das Bild ändert sich nicht.
Begriffe: Die Mengen sind Endänderungen, keine Lernwege. "Mechanismus aufgeklärt" ging zu weit. Die Funktionsweise ist inzwischen für eine Lösung durch Eingriffe und Ablaufprotokoll geprüft (funktion_ERGEBNIS.md).
