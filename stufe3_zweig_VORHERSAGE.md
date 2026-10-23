# stufe3_zweig_VORHERSAGE.md

Geschrieben 23.10.2026 10:39, vor jeder Rechnung. Anlass: Review vom 23.10. zu stufe3_spur2. Die Frage lautet: Zerstören einzelne angenommene Verbesserungen die Zielmöglichkeiten, sofort oder im weiteren Verlauf, und unterscheiden sie sich darin von neutralen Änderungen?

## Bewertung des Reviews

Ich übernehme alle Punkte. Die engere Formulierung steht in stufe3_spur2_ERGEBNIS.md, Fassung 2. Verschiedene Zielprogramme waren schon gezählt (ndist), ihr Verlauf ist fast gleich dem der Konstruktionen. Den Vergleich nur mit neutralen Änderungen lasse ich fallen. Der Einwand stimmt: Ohne Bitgewinn kann ein Start unter 128 Bits keine Lösung erreichen. Die neutralen Änderungen dienen hier nur als Kontrollereignis.

## Methode

Grundlage ist dieselbe Spur wie in stufe3_spur und stufe3_spur2: Regel A, Kopierschutz selfrep1 ≥ 5, 504 Genotypen × 4 Leben, Seed 9201, 16384 Versuche. Jedes Leben wird bis zu zwei Ereignissen deterministisch nachgespielt.
- E1: die erste angenommene Verbesserung, also b_ > ps und Kopie gültig.
- N1: die erste angenommene neutrale Änderung, die die Befehlsklasse der Stelle wechselt, also b_ = ps, Kopie gültig und KIND[alt] ≠ KIND[neu]. Das ist die Kontrolle. Sie ist wie Verbesserungen meist eine Befehländerung, hebt aber die Bits nicht.

Am Ereignis wird der Zustand verzweigt. Zweig a nimmt die Änderung an, Zweig r verwirft sie. Beide laufen mit derselben weiteren Vorschlagsfolge weiter, also demselben Zufallszustand r nach dem Ereignis, 4096 weitere Versuche unter Regel A.

Gemessen werden 6 Zustände je Ereignis: vor dem Ereignis (gleich r zum Zeitpunkt 0), a sofort, a und r nach 1024 weiteren Versuchen, a und r nach 4096. An jedem Zustand laufen dieselbe Zielsuche wie in stufe3_spur2 (50 Bauformen, nval, ndist, D, Ziel vorhanden ja oder nein) sowie Bits und Ausgaben. Zusätzlich wird je Ereignis festgehalten: Zeitpunkt, Stelle, alter und neuer Bytewert, Bitgewinn, ob die Stelle auf dem Weg liegt.

Leben ohne E1 (die Bits steigen nie) oder ohne N1 werden gezählt und fehlen in der jeweiligen Auswertung.

Ort: Hub. Geschätzt 45 Minuten für die Zweige und 60 Minuten für etwa 24000 Zielsuchen.

Hauptmaß ist das Verhältnis q = ndist(Zustand) / ndist(vor dem Ereignis), bei ndist(vor) = 0 nicht definiert und ausgelassen.

## Entscheidungsregel

1. Sofortwirkung: Median q(a sofort) bei E1 höchstens 0,5, und q(a sofort) bei E1 kleiner als bei N1 (Mann-Whitney einseitig, p < 0,01). Dann zerstören Verbesserungen unmittelbar Zielmöglichkeiten, mehr als neutrale Befehländerungen.
2. Folgewirkung: Bei E1 liegt ndist(a, +4096) in mindestens 60 Prozent der Paare unter ndist(r, +4096). Verglichen wird nur, wo beide Werte vorliegen; Gleichstände werden getrennt berichtet. Dann wirkt die Annahme der Verbesserung über die Folgeschritte nach.
3. Prozess statt Einzelmutation: Gilt 2 nicht und liegt der Median ndist(r, +4096)/ndist(vor) bei E1 höchstens 0,5, verliert auch der Zweig ohne die Verbesserung seine Ziele. Dann liegt der Verlust am weiteren Suchprozess und nicht an dieser einen Änderung.

Die Regeln schließen sich nicht aus und werden alle berichtet.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| Z0 | Das Nachspielen bis zum Ereignis gibt dieselben Zustände wie spur2 an den Schnappschüssen vor dem Ereignis | 0,95 |
| Z1 | E1 existiert in 1200 bis 1300 Leben (spur2: 1260 Leben mit höheren Bits am Ende) | 0,90 |
| Z2 | Median q(a sofort) bei E1 höchstens 0,5 | 0,60 |
| Z3 | Median q(a sofort) bei N1 mindestens 0,8 | 0,60 |
| Z4 | Mann-Whitney E1 gegen N1 sofort, p < 0,01 | 0,65 |
| Z5 | E1 a sofort ohne jedes Ziel in mindestens 10 Prozent der Fälle | 0,50 |
| Z6 | Regel 2 erfüllt, mindestens 60 Prozent der Paare | 0,55 |
| Z7 | Median ndist(r, +4096)/ndist(vor) bei E1 höchstens 0,5 | 0,55 |
| Z8 | Median Bitgewinn bei E1 mindestens 2 Bits | 0,50 |

## Grenzen

Ein Seed, ein Checkpoint, 50 Bauformen. Nur das erste Ereignis je Art und Leben, spätere Verbesserungen bleiben ungeprüft. Die Zweige laufen nur 4096 Versuche. ndist ist keine Erreichbarkeitswahrscheinlichkeit.
