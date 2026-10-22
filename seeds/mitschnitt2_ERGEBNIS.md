# mitschnitt2_ERGEBNIS.md

Vorhersage: mitschnitt2_VORHERSAGE.md, geschrieben am 21.10.2026 um 07:24 Uhr vor dem Lauf. Lauf auf dem Hub am 21.10.2026 von 05:24:53 bis 06:20:23 UTC, 16 Threads, ohne Abbruch. Rohdaten lokal unter seeds\mitschnitt2 (133 Dateien Mitschnitt, Checkpoints 1024 und 2048). Tabellen: mitschnitt2_raten.csv, mitschnitt2_bestehen.csv.

## Kontrolle

M0 (P 0,93): erfüllt. Die Checkpoints 1024 und 2048 des Mitschnittlaufs sind Byte für Byte gleich A_s2 aus der Seed-Messung. Der Mitschnitt zeigt also genau diesen Lauf.

## Umfang

6718413 Geburten in der x + 1-Nische mit 724841 verschiedenen Genotypen. 6396907 Geburten haben einen Elter in der Nische. 409994 davon gehen auf den bisherigen Inhaber desselben Platzes zurück. Familien bei Geburt: F 1300934, S0 902963, N 3637707, Andere 876809.

## Nachkommen je Individuum und Epoche nach Alter (Kinder in der x + 1-Nische)

| Alter | S0, 0 bis 1023 | F, 0 bis 1023 | F, 1024 bis 2048 | N, 1024 bis 2048 |
|---|---|---|---|---|
| 0 | 0.096 | 0.148 | 0.151 | 0.268 |
| 1 | 0.112 | 0.193 | 0.197 | 0.249 |
| 2 | 0.126 | 0.209 | 0.215 | 0.235 |
| 3 | 0.136 | 0.211 | 0.219 | 0.225 |
| 4 | 0.144 | 0.209 | 0.217 | 0.217 |
| 5 | 0.147 | 0.206 | 0.215 | 0.211 |
| 6 | 0.149 | 0.202 | 0.214 | 0.206 |
| 7 | 0.151 | 0.198 | 0.207 | 0.203 |
| 4-63 | 0.134 | 0.191 | 0.202 | 0.201 |

## Bestehen als aktiver Partner nach Alter

| Alter | S0, 0 bis 1023 | F, 0 bis 1023 | F, 1024 bis 2048 | N, 1024 bis 2048 |
|---|---|---|---|---|
| 0 | 0.060 | 0.325 | 0.326 | 0.996 |
| 1 | 0.172 | 0.616 | 0.615 | 1.000 |
| 2 | 0.288 | 0.770 | 0.770 | 1.000 |
| 3 | 0.399 | 0.852 | 0.855 | 1.000 |

Die Expositionen je Zelle liegen meist bei Zehntausenden bis Millionen. Klein sind sie nur für N im Abschnitt 0 (etwa 4000 bis 21000) und S0 im Abschnitt 1 (unter 130), siehe mitschnitt2_raten.csv.

## Abgleich

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| M1 | 1024 bis 2048: N bei Alter 0 mindestens 1,5-mal F | 0,70 | erfüllt, 0.268 / 0.151 = 1.78 |
| M2 | 1024 bis 2048: N zu F bei Alter 4 und mehr unter 1,2 | 0,50 | erfüllt, 0.201 / 0.202 = 1.00 |
| M3 | Bestehen bei Alter 0 höchstens 0,1 neben offline (F etwa 0,33, N etwa 0,96) | 0,65 | erfüllt, F 0.326, N 0.996 |
| M4 | 0 bis 1023: F bei Alter 0 mindestens 1,5-mal S0 | 0,50 | erfüllt, knapp: 0.148 / 0.096 = 1.54 |
| M5 | erste 1000 N: mindestens 50 Prozent ohne Elter aus anderer Nische | 0,60 | erfüllt, 931 mit Elter in x + 1, 32 ohne zugeordneten Elter, 37 mit Elter aus anderer Nische (36 aus x, 1 aus 2x) |

## Lesart

Gezeigt, für Seed 2 und die x + 1-Nische:

1. Der Vorsprung bei Geburt besteht auch in der Suppe. Junge N bestehen fast immer, junge F nur zu einem Drittel. Bei Alter 0 bekommen N 1.78-mal so viele Nachkommen wie F. Die Ausführungschance aus dem Bestehen, 0,3 + 0,7 · p, ergibt ein Verhältnis von 1.89. Der Vorteil bei den Nachkommen entspricht also weitgehend dem Vorteil beim Bestehen.
2. Mit dem Alter verschwindet der Vorteil. Ab Alter 4 sind die Raten von N und F gleich (Verhältnis 1.00). F holt durch Lernen auf, sein Bestehen steigt von 0,33 auf 0,85 bis Alter 3. Der Unterschied zwischen den Familien liegt damit in den ersten Lebensepochen.
3. Dasselbe Muster erklärt den ersten Wechsel. Der Startkopierer S0 lernt x + 1 noch langsamer als F: Er besteht bei Alter 0 nur zu 0.06, bei Alter 3 zu 0.40. F bekommt in allen Altersstufen mehr Nachkommen als S0, bei Alter 0 1.54-mal so viele. Die '++'-Familie setzt sich also durch, weil sie x + 1 schneller lernt als der Startkopierer.
4. Die N entstehen in der x + 1-Nische selbst. Von den ersten 1000 N-Geburten haben 93 Prozent einen Elter in dieser Nische, meist schon ein N (727) oder ein Programm der Klasse Andere (204). Nur 3,7 Prozent stammen von Eltern aus einer anderen Nische. N gibt es schon früh, aber selten. Im ersten Abschnitt sind sie bei Alter 0 schon im Vorteil (Rate 0.263 gegen 0.148 für F) und breiten sich danach aus.

Damit ergibt sich für die x + 1-Nische eine Abfolge von drei Familien, und jede erreicht die Leistung früher im Leben als die vorige:

1. S0 muss viel lernen.
2. F lernt schneller.
3. N kann die Aufgabe fast schon im Erbgut.

Gedeutet ist das eine schrittweise Verlagerung vom Lernen ins Erbgut, wie sie der Baldwin-Effekt beschreibt, hier bei der leichten Aufgabe x + 1. Der erste Schritt (S0 zu F) ist Auslese nach Lernbarkeit, denn auch F besteht ohne Lernen nicht. Der zweite Schritt (F zu N) ist eine teilweise genetische Übernahme. Den Antrieb liefert in beiden Schritten der Vorteil in den ersten Lebensepochen. Das ist bekannte Theorie (Hinton und Nowlan 1987, Mayley 1996), hier in einem Seed und einer Nische beobachtet. Eine Rechenstrafe für das Lernen braucht es dafür nicht. Ganz übernommen ist die Aufgabe nicht: N liegt bei x = 0 meist noch falsch, und das Lernen behebt das.

Nicht gezeigt:

- Ob das in anderen Seeds und in der x-Nische genauso abläuft. Mitgeschnitten ist nur Seed 2 und die x + 1-Nische.
- Wie die 2x-Nische zu ihrer Zusammensetzung kommt. Sie war nicht protokolliert.
- Kinder, die in andere Nischen geboren werden, fehlen in den Raten.
- Eine Kopie auf einen Platz mit genau gleichem Inhalt zählt nicht als Geburt, weil sich keine Bytes ändern. Das senkt die gemessene Rate häufiger Familien, hier vor allem N im zweiten Abschnitt. Der Vorteil von N bei Alter 0 wäre ohne diese Verzerrung eher größer. Ob die Gleichheit ab Alter 4 davon beeinflusst ist, lässt sich hier nicht trennen.
- Die Elternzuordnung beruht auf Byte-Ähnlichkeit (mindestens 56 von 64 Bytes).

## Einordnung

Zusammen mit seeds_ERGEBNIS.md, seeds_nachtrag_ERGEBNIS.md und abloesung_ERGEBNIS.md: Lernen ändert in dieser Suppe, welches Erbgut sich durchsetzt. In der x + 1-Nische geht die Entwicklung dabei in Richtung genetischer Übernahme der leichten Aufgabe. Der Baustein, der 2x leicht lernbar machte, war Teil einer Zwischenstufe dieser Entwicklung und verschwindet mit ihr. Für 2x selbst gibt es keine genetische Übernahme. Ein möglicher Grund: Dort fehlt jeder Vorteil bei Geburt, denn ein Beinahe-Programm stimmt nur bei x = 0 und x = 1 und besteht die Prüfung mit drei verschiedenen Eingaben deshalb nie. Geprüft ist dieser Grund nicht.
