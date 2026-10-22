# seeds_VORHERSAGE.md

Geschrieben: 20.10.2026, etwa 21:15 Uhr (Europe/Berlin), vor jeder Rechnung dieses Tests.

## Frage

Verändert das Lernen, welches Erbgut sich in der 2x-Nische durchsetzt? Gemessen wird das daran, wie leicht aus diesem Erbgut 2x gelernt wird. Bisher gibt es dafür nur einen Seed (lernzeit_ERGEBNIS.md).

## Warum A gegen B und keine eigene Bedingung C

Im Code wirkt die Arbeitskopie nur über den Wert passed auf die Suppe. Er bestimmt die Chance, als aktiver Partner zu laufen (p_succ 1,0 gegen p_base 0,3). Mutation, Paarung und das Ausführen der Kopierprogramme hängen nur am Erbgut und an hashbasiertem Zufall nach Seed, Epoche und Platz. Eine Bedingung C, also Lernen mit Bestehen am Erbgut, erzeugt deshalb dieselbe Suppe wie B ohne Lernen. Das folgt aus dem Code, ein eigener Byte-Vergleich dafür wird nicht gerechnet. Der frühere Vorschlag mit eigenen C-Läufen ist damit zurückgenommen.

A und B starten bei gleichem Seed mit derselben Suppe, und ihr einziger Unterschied ist das Lernen. Ein Unterschied zwischen A und B zum selben Zeitpunkt geht deshalb auf das Lernen zurück. Über welchen Weg es wirkt, bleibt offen: direkt über Lernerfolge in der 2x-Nische oder indirekt über Verdecken in den Nischen x und x + 1 und Einwanderung.

## Läufe

- A: soup2b_lern.py mit den Parametern von lern256_A_L256: 3 Nischen zu 128 × 128, cnp 0,05, steps 4096, p_succ 1,0, p_base 0,3, select exact, learn 256, log_every 128, ck_every 1024, selfrep_every 4096. Neu sind die Seeds 2, 3, 4 und 5 mit je 4096 Epochen, gerechnet auf dem Hub. Seed 1 ist lern256_A_L256, dort werden die Checkpoints bis 4096 verwendet. Laut hub_tempo_ERGEBNIS.md sind die Läufe unabhängig von Rechner und Thread-Zahl.
- B: dasselbe mit learn 0, wie lern256_B_L0. Neu sind die Seeds 2 bis 5 mit je 4096 Epochen, lokal gerechnet. Seed 1 ist lern256_B_L0.
- Ein abgebrochener Lauf wird ab dem letzten Checkpoint fortgesetzt und als Nachtrag vermerkt. Das Ergebnis ist dasselbe, weil die Suppe vollständig bestimmt ist.

## Messung

- Für jeden Seed (1 bis 5), jede Bedingung (A, B) und jeden Checkpoint (1024, 2048, 3072, 4096) gibt es eine Teilmessung. Das sind 40 Teilmessungen, davon 32 neu für die Seeds 2 bis 5 und 8 für Seed 1.
- Verfahren: lernbar.py, wörtlich die Funktion lifetimes2 aus der lernzeit-Messung. Je Teilmessung werden alle 16384 Bänder der 2x-Nische mit je 3 Leben verwendet, also 49152 Leben. Seed 777, gleiche Zufallsfolgen je Lebensindex in allen Teilmessungen. Ein zufälliges Byte an zufälliger Stelle wird behalten, wenn die Bits für 2x nicht sinken. Die Schrittgrenze ist 4096 beim Lernen und beim Prüfen.
- Hauptkennzahl: Treffer, also Leben mit voller 2x-Lösung, nach 2560 Versuchen. Nebenkennzahl: Treffer nach 10240 Versuchen.
- Klassen des Erbguts nach den Ausgaben unter 4096 Schritten: Beinahe, x + 1 voll, x, Rest. Dazu wird gezählt, wie viele Bänder 2x schon im Erbgut lösen (geno2x).
- Die Zahl der Leben steht damit vorab fest. Erwartete Trefferzahlen nach Seed 1 bei S = 2560: A um 30 bis 60, B um 15 je Teilmessung.

## Kontrollen

- V0: Die vier schon bekannten Teilmessungen von Seed 1 (A 1024, A 4096, B 1024, B 4096) ergeben genau 29, 59, 15 und 15 Treffer bei S = 2560 und 102, 240, 57 und 59 bei S = 10240. P = 0,97
- V0h: Wird ein Teil der Messung auf dem Hub gerechnet, reproduziert der Hub vorher A 4096 von Seed 1 mit genau 59 und 240 Treffern. P = 0,93

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| V1 | Hauptkennzahl, Hauptvergleich: Bei Epoche 4096 hat A in allen 5 Seeds mehr Treffer als B (S = 2560, Punktwerte). | 0,55 |
| V1b | Dasselbe in mindestens 4 von 5 Seeds. | 0,75 |
| V2 | Gepoolt über die 5 Seeds ist das Verhältnis der Treffer A 4096 zu B 4096 bei S = 2560 mindestens 1,5. | 0,70 |
| V3 | Der Anteil Beinahe in der 2x-Nische ist bei Epoche 4096 in allen 5 Seeds in A höher als in B. | 0,65 |
| V4 | Auf die gemeinsame Klassenverteilung standardisiert (Jeffreys, wie lernzeit Fassung 3) liegt das gepoolte Verhältnis A 4096 zu B 4096 bei S = 2560 unter 1,3. Der Unterschied ginge dann vor allem auf die Zusammensetzung zurück. | 0,55 |
| V5 | Anstieg in A: A 4096 hat in mindestens 4 von 5 Seeds mehr Treffer als A 1024 (S = 2560). | 0,50 |
| V6 | In keinem Seed und keinem Checkpoint lösen 2x im Erbgut mindestens 1 % der Bänder der 2x-Nische (geno2x). | 0,90 |

## Entscheidungsregel

- Hauptaussage „Lernen verändert in dieser Suppe das Erbgut der 2x-Nische in Richtung höherer Lernbarkeit“: Sie gilt, wenn V1 eintrifft. Das ist ein Vorzeichentest über 5 Seeds, einseitig p = 0,031. Bei 4 von 5 heißt es „Hinweis, nicht gesichert“ (p = 0,19).
- Treffen V1 und V4 beide ein, wirkt das Lernen über die Zusammensetzung der Programmklassen. Innerhalb der Klassen ist dann kein Unterschied gesichert.
- Trifft V1 nicht ein, ist der Befund von Seed 1 nicht verallgemeinerbar.
- Gepoolte Verhältnisse werden zusätzlich mit Jeffreys-Intervallen angegeben. Dabei gelten die Leben als unabhängig, und die Streuung zwischen den Seeds wird nicht erfasst. Die Intervalle sind daher zu eng, entschieden wird über den Vorzeichentest. Je Seed werden alle Zahlen einzeln berichtet.

## Was dieser Test nicht prüft

- Ob 2x ins Erbgut übergeht. Erwartet wird: nein, siehe V6.
- Über welchen Weg das Lernen wirkt, direkt in der 2x-Nische oder über Verdecken in den Nischen x und x + 1. Das ließe sich später mit Lernen nur in einzelnen Nischen trennen.
- Teilweise Vererbung, Lernkosten, andere Aufgaben als 2x, andere Lernstärken als L = 256.

## Kosten und Ablauf

- A auf dem Hub: 4 Läufe gleichzeitig mit je 4 Threads, etwa 6,8 s je Epoche im späten Zustand. Das ergibt bis zu etwa 8 Stunden, frühe Epochen sind vermutlich billiger.
- B lokal: 4 Läufe, je wenige Minuten.
- Lernbarkeit: lernzeit brauchte 48 Minuten für 6 Teilmessungen lokal, also etwa 8 Minuten je Teilmessung. Für 36 Teilmessungen sind das lokal etwa 5 Stunden. Die B-Teilmessungen und Seed 1 (20 Stück) laufen lokal, während der Hub A rechnet. Die 16 A-Teilmessungen laufen danach auf dem Hub oder lokal.
- Gesamt etwa 10 bis 12 Stunden Wartezeit.
- Der Hub ist ein geteilter TLJH-Server. Rechnen andere mit, verlängert sich die Zeit.
