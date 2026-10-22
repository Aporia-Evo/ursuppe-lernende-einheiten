# Ergebnis: Kann der Lerner das Tal zu 2x in einem Leben überbrücken? (Offline-Test, post hoc zum Pilot)

Vorhersage: lernbarkeit_VORHERSAGE.md, vor der Rechnung geschrieben. Gerechnet am 19.10.2026.

## Ergebnisse (Anteil der Leben mit voller 2x-Lösung bei S = 40 / 160 / 640 / 2560 Schritten)
(a) x + 1-Programme, 10 000 Leben: 0.0000 / 0.0000 / 0.0000 / 0.0002. Bestes Ergebnis 100 / 100 / 120 / 128 Bits, Median 96.
(b) Bänder der 2x-Nische, 2000 Leben: 0.0000 / 0.0000 / 0.0000 / 0.0000. Bestes Ergebnis 100 / 100 / 116 / 119.
(c) Kontrolle [->+a<], 2000 Leben: 0.0020 / 0.0020 / 0.0020 / 0.0020.

## Die beiden Treffer aus (a)
Beide sind echte Schleifenlösungen und stimmen auch mit 4096 Schritten. Bei x = 15 machen sie 14 Rücksprünge.
Programm 1 (Start: häufigstes x + 1-Programm) lernt ·[->········++······<·,·····]·········· und überschreibt den Rest.
Programm 5 lernt [··>·+······+···<···········-·]. Gegenüber dem Startprogramm genügen 4 Ersetzungen (Position 5 ] zu +, 16 Füllbyte zu <, 28 } zu -, 30 Füllbyte zu ]). Das passt zur Talbreite aus tal_ERGEBNIS.md.
Der Lerner kommt hinüber, weil er gleich gute Änderungen annimmt und so neutral driftet. Die Kopiererbytes überschreibt er dabei. Das schadet nicht, denn kopiert wird das Erbgut, nicht die Arbeitskopie.

## Vorhersagen
L1 (kein Treffer aus a und b, P 0,90): nicht eingetroffen, 2 Treffer aus (a) bei S = 2560.
L2 (Kontrolle 5 % bis 25 %, P 0,70): nicht eingetroffen, nur 0,2 %. Grund: Die meisten Leben fallen in den ersten 40 Schritten auf die Konstante 0 (96 Bits, besser als die 88 von x), und von dort führt der Ein-Schritt-Weg nicht mehr weiter.
L3 (beste Bits aus a unter 110, P 0,60): nicht eingetroffen, Maximum 128.

## Bedeutung
Erstmals überquert in diesem Projekt etwas das Tal zu 2x, und zwar nur mit Lernen. Die Rate ist klein (etwa 2 von 10 000 Leben bei 2560 Lernschritten, 0 von 10 000 bei 640), aber in einer Nische mit rund 1600 neuen Leben je Epoche wäre sie sichtbar, falls dort x + 1-Erbgut lebt. Das ist die Lage von Hinton und Nowlan (1987): Lernen macht ein sonst nadelförmiges Ziel erreichbar. Ob daraus in der Suppe eine Assimilation ins Erbgut wird, ist offen und muss im Lauf geprüft werden.
Einschränkungen: 512 Schritte je Ausführung, Startprogramme aus einem einzigen Seed, die Bänder der 2x-Nische (b) schaffen es nicht.

## Nachtrag 19.10.2026 (grenze_ERGEBNIS.md)
Diese Rechnung lief mit 512 Ausführungsschritten, die Suppe nutzt 4096. Gelernte 2x-Lösungen brauchen oft 600 bis 1000 Schritte und wurden hier deshalb als falsch gezählt. Mit 4096 Schritten ergeben sich aus dem Erbgut der 2x-Nische von Lauf A bei S = 2560 52 Treffer auf 49152 Leben statt 4. Die Zahlen oben gelten nur für die Grenze 512.
