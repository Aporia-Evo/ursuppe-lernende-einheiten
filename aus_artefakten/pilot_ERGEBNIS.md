# Pilot 2b: Ergebnis (abgeschlossen 18.10.2026, 21:16 Uhr; Grundlage ist die vorläufige Fassung vom 18.10.2026, 18:46 Uhr)

Offengelegter Vorlauf, zählt nicht als Ergebnis. L = 0 und L = 4 sind fertig (4096 Epochen, ohne Abbruch). L = 16 ist ein abgebrochener Lauf: Die Colab-Sitzung endete nach Epoche 3200, auf Drive liegt der Checkpoint von Epoche 2048. Der Nutzer hat entschieden, den Lauf nicht fortzusetzen. Er wird bis Epoche 3200 gewertet und als abgebrochen geführt. Quelle: Logs aus dem Drive-Ordner bff_2b_pilot, ausgewertet mit der Auswertungszelle des Notebooks.

## Kennzahlen je Stufe

| Stufe | gelöst ab Epoche L = 0 / 4 / 16 | voll richtig am Ende, Kopie (Band) L = 0 | L = 4 | L = 16 (Stand 3200) |
|---|---|---|---|---|
| x | 576 / 384 / 64 | 96.8 % (96.8 %) | 96.9 % (96.1 %) | 97.0 % (92.8 %) |
| x+1 | 1728 / 704 / 512 | 47.0 % (47.0 %) | 94.0 % (93.0 %) | 60.4 % (4.3 %) |
| 2x | nie / nie / nie | 0.0 % (0.0 %) | 0.0 % (0.0 %) | 0.0 % (0.0 %) |
| 3x+1 | nie / nie / nie | 0.0 % (0.0 %) | 0.0 % (0.0 %) | 0.0 % (0.0 %) |
| 5x+3 | nie / nie / nie | 0.0 % (0.0 %) | 0.0 % (0.0 %) | 0.0 % (0.0 %) |
| x^2 | nie / nie / nie | 0.0 % (0.0 %) | 0.0 % (0.0 %) | 0.0 % (0.0 %) |
| x^2+x | nie / nie / nie | 0.0 % (0.0 %) | 0.0 % (0.0 %) | 0.0 % (0.0 %) |
| 2x^2+1 | nie / nie / nie | 0.0 % (0.0 %) | 0.0 % (0.0 %) | 0.0 % (0.0 %) |

"Gelöst ab" ist die Epoche des ersten von zwei aufeinanderfolgenden Logpunkten mit mindestens 10 % voll richtig an der Arbeitskopie.

Zeit pro Epoche (T4): L = 0 0,04 s, L = 4 0,88 s, L = 16 2,49 s (bis Epoche 3200). Fast alles davon ist Test und Lernen. Gegenüber der Messung über 64 Epochen vor dem Pilot (0,58 und 1,57 s) wurde das Lernen im Lauf teurer.

Kopierer laut Detektor am Ende (bei L = 16 Epoche 3072): 88 bis 97 % in allen Nischen und Läufen, Start 50 %.

## Abgleich mit den Vorhersagen

- Q1 erfüllt (schon vor dem Pilot entschieden, Faktor 30).
- Q2 (x und x + 1 in allen drei Läufen gelöst, P = 0,70): erfüllt.
- Q3 (x² in keinem Lauf gelöst, P = 0,85): erfüllt. Kein Lauf kam über x + 1 hinaus.
- Q4 (Kopierer am Ende über 10 %, P = 0,75): erfüllt. Mittel über die Nischen bei Epoche 4096: L = 0 91.8 %, L = 4 92.3 %. Bei L = 16 gibt es keinen Wert bei 4096, der letzte Detektorwert stammt aus Epoche 3072: 90.7 %. Für L = 16 ist Q4 deshalb nur auf diesem Stand erfüllt.

## Beobachtungen (post hoc)

- Keine Nische ab 2x kommt in irgendeinem Lauf über 0 % bestanden hinaus. Die Selektion hat dort kein Signal, weil Bestehen alle drei Eingaben exakt verlangt. Zwischen x + 1 (ohne Schleife lösbar) und 2x (braucht eine Schleife) gibt es keinen Zwischenschritt, der belohnt wird.
- Lernen beschleunigt die leichten Stufen. x gelöst ab Epoche 576 (L = 0), 384 (L = 4), 64 (L = 16). x + 1 ab 1728, 704, 512.
- Bei L = 16 ist x + 1 in 60 % der Arbeitskopien gelöst, aber nur in 4 % der vererbten Bänder. Bei L = 4 sind es 94 % und 93 %. Das passt zum bekannten Verdeckungseffekt (starkes Lernen senkt den Selektionsdruck auf das Erbgut). Ein Seed je Bedingung, also nur ein Hinweis.
- Geburten pro Band und Epoche: etwa 0,2 in den Nischen x und x + 1, 0,1 in allen anderen.

Abbildung: pilot_verlauf_x_x1.png.

## Nachtrag: abgebrochener Lauf L = 16

Die Sitzung brach während des Laufs ab. Logs liegen bis Epoche 3200 vor, der letzte vollständige Checkpoint auf Drive ist von Epoche 2048. Der Lauf wurde auf Entscheidung des Nutzers nicht fortgesetzt. Parameter wurden nicht geändert. Alle Zahlen zu L = 16 in dieser Datei beziehen sich auf Epoche 3200, beim Detektor auf Epoche 3072.

## Folgerung für die Hauptläufe

Mit der jetzigen Leiter und dem jetzigen Test kann 2b die Frage nicht beantworten. Keine Bedingung erreicht eine Stufe über x + 1, also gibt es nach oben keinen Unterschied zu messen. Vor den Hauptläufen muss sich etwas ändern. Optionen, zu entscheiden durch den Nutzer: ein langer Lauf ohne Lernen zur Klärung, ob 2x nur Zeit braucht; Zwischenstufen in der Leiter; eine abgestufte Selektion nach richtigen Bits.
