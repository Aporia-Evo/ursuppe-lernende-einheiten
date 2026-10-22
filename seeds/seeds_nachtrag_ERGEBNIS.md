# seeds_nachtrag_ERGEBNIS.md

Vorhersage: seeds_nachtrag_VORHERSAGE.md, Fassung 1 (N1 bis N5) vor der Rechnung, Fassung 2 (Z1 bis Z3) nach N1 bis N4 und N2b und vor Z1 bis Z3 und N5. Alles ist post hoc. Gerechnet am 21.10.2026 ab 06:22 Uhr, nur mit vorhandenen Checkpoints und lb-Dateien. Die Selbstkopier-Proben liegen in seeds\n5_proben.npz.

## Die frühe Familie

In allen vier Seeds 2 bis 5 ist das häufigste Gerüst der 2x-Nische bei Epoche 1024 dasselbe: {[.>{]++]{>.[{. Das ist der Startkopierer {[.>{]···]{>.[{ mit zwei '+' zwischen den beiden Hälften, zum Beispiel {[.>{]·····+········································+·····]{>.[{ (Seed 4).

| Seed | Genotypen | Gerüste | Anteil des Gerüsts an der 2x-Nische | in x | in x + 1 |
|---|---|---|---|---|---|
| 2 | 5539 | 272 | 59.6 % | 49.3 % | 72.0 % |
| 3 | 5714 | 418 | 36.3 % | 7.1 % | 58.6 % |
| 4 | 5765 | 262 | 65.7 % | 65.7 % | 81.4 % |
| 5 | 5836 | 263 | 69.1 % | 67.8 % | 85.1 % |

Es handelt sich um eine Familie mit vielen Füllbyte-Varianten (über 5500 verschiedene Genotypen), nicht um einen einzelnen Klon.

## Wie sie 2x lernt

In 626 von 627 Treffern aus A 1024 (Seeds 2 bis 5) wird ein ']' gelöscht, in 623 Fällen das an Stelle 5. Danach reicht die Schleife vom '[' an Stelle 1 bis zum hinteren ']' an Stelle 58 und umfasst beide '+'. Das ist derselbe Kernschritt wie beim Ausreißer P1. P1 (Gerüst {[.>{]++.}<,}+]{>.[{) ist ein Verwandter mit 6 zusätzlichen Befehlen.

## Verlauf in A (Anteil des Gerüsts in Prozent, x / x + 1 / 2x)

| Seed | 1024 | 2048 | 4096 |
|---|---|---|---|
| 2 | 49.3 / 72.0 / 59.6 | 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 0.0 |
| 3 | 7.1 / 58.6 / 36.2 | 0.0 / 0.0 / 0.3 | 0.0 / 0.1 / 0.1 |
| 4 | 65.7 / 81.4 / 65.7 | 0.0 / 0.1 / 0.3 | 0.0 / 0.0 / 0.0 |
| 5 | 67.8 / 85.1 / 69.1 | 0.4 / 0.4 / 4.9 | 0.0 / 0.0 / 0.0 |

In B (Seeds 1 bis 5) liegt der Anteil bei 1024 in allen Nischen unter 0,15 Prozent. In A Seed 1 sind es bei 1024 höchstens 0,4 Prozent.

## Die Nachfolger

Die Beinahe-Bänder, die bei 2048 die 2x-Nische stellen, sind ebenfalls Kopierer-Varianten. Die häufigsten Gerüste sind {[.>{]+,},+]{>.[{ (Seed 2), {[.>{]+},+}]{>.[{ (Seed 3), {[.>{]}+,,+}]{>.[{ (Seed 4) und {[.>{]+,}},+]{>.[{ (Seed 5). Ihr Gerüst kommt zu 97,5 bis 97,6 Prozent zur selben Zeit auch in der x + 1-Nische vor. Bei 1024 kamen sie fast nirgends vor (Seeds 3 bis 5: 0 bis 5,2 Prozent in x + 1). In Seed 2 waren es 87 Prozent, dort aber auch in der 2x-Nische.

Selbstkopier-Test (256 Proben je Gruppe und Seed): Die frühe Familie erreicht in allen Seeds 100 Prozent, die Beinahe-Nachfolger 96 bis 98 Prozent. Der Test erreicht bei beiden fast den Höchstwert und kann sie deshalb kaum unterscheiden.

## Abgleich

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| N1 | häufigstes Gerüst mindestens 50 Prozent der 2x-Nische in Seed 4 und 5 | 0,70 | erfüllt, 65,7 und 69,1 Prozent |
| N2 | häufigstes Gerüst bis auf höchstens 3 Befehle gleich P1, in mindestens einem Seed | 0,25 | nicht erfüllt, Abstand 6 in allen Seeds. Der Lernweg ist aber derselbe (N2b) |
| N2b | in mindestens der Hälfte der Treffer wird ein ']' gelöscht | 0,60 | erfüllt, 626 von 627 |
| N3 | Gerüst in x + 1 unter 5 Prozent bei 1024 | 0,60 | nicht erfüllt, 59 bis 85 Prozent |
| N4 | Beinahe bei 2048 mit Gerüst, das bei 1024 in x + 1 und nicht in 2x vorkam, mindestens 50 Prozent | 0,45 | nicht erfüllt, 0 bis 2,6 Prozent |
| N5 | mehr Selbstkopierer bei Beinahe als bei der frühen Familie, in mindestens 3 von 4 Seeds | 0,55 | nicht erfüllt, umgekehrt: 96 bis 98 gegen 100 Prozent, nahe am Höchstwert |
| Z1 | Gerüst in B und in A Seed 1 unter 5 Prozent | 0,60 | erfüllt, höchstens 0,4 Prozent |
| Z2 | Beinahe-Gerüste bei 2048 gleichzeitig in x + 1, mindestens 50 Prozent | 0,60 | erfüllt, 97,5 bis 97,6 Prozent |
| Z3 | Gerüst bis 4096 in allen Nischen unter 5 Prozent | 0,50 | erfüllt, höchstens 0,1 Prozent, schon bei 2048 meist unter 0,5 Prozent |

## Lesart

Gezeigt:

1. Die frühe Phase hoher 2x-Lernbarkeit ist keine Besonderheit der 2x-Nische. In 4 von 5 Seeds mit Lernen breitet sich bis Epoche 1024 eine Kopierer-Familie mit zwei eingefügten '+' über die ganze Suppe aus. Ohne Lernen geschieht das in keinem Seed.
2. Diese Familie lernt 2x mit einem einzigen Kernschritt, dem Löschen des ']' an Stelle 5. Daher kommt ihre hohe 2x-Lernbarkeit. P1 gehört zu ihrer Verwandtschaft.
3. Zwischen 1024 und 2048 wird sie in allen Nischen von anderen Kopierer-Varianten abgelöst, die genetisch fast x + 1 rechnen (Beinahe). Diese treten in der x + 1-Nische und in der 2x-Nische gleichzeitig auf.

Nicht gezeigt, nur naheliegend:

- Warum sich die '++'-Familie nur mit Lernen ausbreitet. Möglich ist, dass sie für die leichten Aufgaben (x, x + 1) gut lernbar ist und darüber Erfolgschance gewinnt. Das wäre Auslese nach Lernbarkeit, aber für die leichten Aufgaben, und ihre 2x-Lernbarkeit wäre ein Nebeneffekt.
- Warum die Beinahe-Varianten sie verdrängen. Im verwendeten Selbstkopier-Test sind die Nachfolger nicht überlegen. Ihr tatsächlicher Fortpflanzungserfolg kann trotzdem verschieden sein, etwa durch Interaktionsgelegenheiten, Partner und Nachbarschaft. Ein Kandidat: Ein neugeborenes Band beginnt mit dem Erbgut als Arbeitskopie. Die Prüfung zieht je Band und Epoche drei verschiedene Eingaben aus 0 bis 15. Ein Programm, das nur bei x = 0 falsch liegt, besteht sie deshalb ohne Lernen mit 13/16 = 81,25 Prozent. Die '++'-Familie muss dafür vielleicht erst lernen. Im Code lernt jedes Band in einer Epoche vor seiner Prüfung, ein Vorsprung entsteht also nur, wenn 256 Versuche dafür nicht reichen. Das wäre ein Schritt in Richtung genetischer Übernahme in der x + 1-Nische. Nicht geprüft.
- Ob die Entwicklung der leichten Nischen die der 2x-Nische verursacht, ist offen. Gleichzeitiges Vorkommen derselben Gerüste in mehreren Nischen belegt weder Herkunft noch Richtung der Übertragung.

## Korrekturhinweis (Fassung 2, 21.10.2026, nach Review)

Fassung 1 sagte, die 2x-Nische werde offenbar von dem bestimmt, was sich in den anderen Nischen durchsetzt. Das ging über die Daten hinaus, weil gleichzeitiges Vorkommen keine Richtung zeigt. Fassung 1 sagte außerdem, am Kopieren liege es vermutlich nicht. Gezeigt ist nur, dass die Nachfolger im verwendeten Selbstkopier-Test nicht überlegen sind. Neu ist die Angabe zur Prüfregel (drei verschiedene Eingaben, 13/16 für ein Programm, das nur bei x = 0 falsch liegt) und zur Reihenfolge Lernen vor Prüfung. Fassung 1 bleibt als frühere Artefaktversion erhalten.
