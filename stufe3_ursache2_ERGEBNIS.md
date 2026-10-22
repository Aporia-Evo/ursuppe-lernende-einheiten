# stufe3_ursache2_ERGEBNIS.md

Korrekturhinweis: Fassung 2 nach einem externen Review. Geändert sind die Kurzfassung und die Deutungspunkte 1 bis 3. Fassung 1 behauptete, die konstruierten Kombinationsprogramme könnten genetisch 2x und kopieren. Gezeigt war dort aber nur, dass sie kopieren und 2x leichter lernen. Außerdem wurde aus 0 von 896 auf das Fehlen einer lernfähigen Untergruppe geschlossen, und der Lerner wurde als in einer Sackgasse beschrieben. Beides ging über die Daten hinaus. Zahlen und Vorhersagen sind unverändert. Fassung 1 bleibt als frühere Artefaktversion erhalten.

Geschrieben 22.10.2026 00:12. Vorhersage: stufe3_ursache2_VORHERSAGE.md Fassung 2, mit Nachtrag D. Nachtrag D wurde nach Ansicht der Ergebnisse geschrieben, vor seiner Rechnung, und ist post hoc. Skripte: stufe3_ursache2.py und stufe3_ursache2_D.py, lokal. Rohdaten in ursuppe_2b\stufe3_ursache2.

## Ergebnis in drei Sätzen (Fassung 2)

Die 14 gelernten 2x-Lösungen kopieren im Selbstkopietest nicht, ihre Geburtserbgüter kopieren alle. Die Wiederholung liefert keinen Nachweis, dass diese Geburtserbgüter 2x besser lernen als die Population. Von einer 2x-Lösung aus wäre 3x nur eine Ersetzung entfernt, mit der bisherigen Annahmeregel wird es aber viel seltener erreicht als mit Vorschlägen am unveränderten Programm.

## Vorprüfung

- Handlösung 4x (Stufe 11, neu in soup3.py) besteht 16 von 16.
- Die Wiederholung des Gleichheitstests V2 ist Byte für Byte gleich.
- Die 14 Lösungen ließen sich identisch wiederherstellen.

## Zahlen

Kopiertest (Selbstkopietest, Schwelle 5, Höchstwert 64):

| Programme | vorwärts | rückwärts | mindestens eine Richtung |
|---|---|---|---|
| 14 Geburtserbgüter | 14 | 14 | 14 (alle mit Wert 64) |
| 14 gelernte 2x-Lösungen | 0 | 0 | 0 (alle mit Wert 0) |
| 128 Erbgüter der Stichprobe | 114 | 111 | 114 |

Lernen, je Programm 64 Leben, Stichprobe je Erbgut 4 Leben:

| Start | Ziel | Versuche | Erfolge |
|---|---|---|---|
| 2x-Lösungen | 3x | 256 | 15 von 896 |
| 2x-Lösungen | 3x | 1024 | 23 von 896 |
| 2x-Lösungen | 4x | 256 | 0 von 896 |
| 2x-Lösungen | 4x | 1024 | 0 von 896 |
| 2x-Lösungen | 2x + 1 | 1024 | 18 von 896 |
| Geburtserbgut | 2x, 3x, 4x, 2x + 1 | 1024 | je 0 von 896 |
| Geburtserbgut | Trittstein 2x dann 3x | 1024 | 0 von 896 |
| Geburtserbgut | direkt 3x | 1024 | 0 von 896 |
| Stichprobe 512 | 2x | 1024 | 2 von 2048 |
| Stichprobe 512 | 3x, 4x, 2x + 1, Trittstein, direkt | 1024 | jeweils 0 von 2048 |

Nachtrag D, 2x-Lösungen zu 3x, 256 Versuche, dieselben Zufallszahlen:

| Lerner | Erfolge | erfolglose Leben mit gestiegener Bitzahl | Bits zu Beginn, am Ende bei Misserfolg |
|---|---|---|---|
| echte Regel „nicht schlechter“ | 15 von 896 (0.017) | 1.00 | 84, 93.4 |
| ohne Drift (nur volle Lösung angenommen) | 350 von 896 (0.391) | 0 | 84, 84 |
| analytisch aus den Nachbarzählungen | 0.405 | | |

Der echte Lauf reproduziert L 3x_256 genau (15 Erfolge).

## Vorhersagen

| Nr | P | Ergebnis |
|---|---|---|
| V0 | 0,95 | erfüllt |
| K1 mindestens 12 der 14 Geburtserbgüter kopieren | 0,80 | erfüllt, 14 |
| K2 höchstens 4 der 14 Lösungen kopieren | 0,70 | erfüllt, 0 |
| L1 3x aus 2x-Lösung in 256 Versuchen zwischen 0,2 und 0,7 | 0,65 | verfehlt, 0,017 |
| L2 4x seltener als L1 | 0,75 | erfüllt, 0 |
| L3 2x + 1 höchstens 0,02 | 0,80 | knapp verfehlt, 18 von 896 = 0,0201 |
| G1 2x vom Geburtserbgut zwischen 0,02 und 0,4 | 0,60 | verfehlt, 0 von 896 |
| G2 3x vom Geburtserbgut unter 0,02 | 0,75 | erfüllt, 0 |
| S1 Trittstein mindestens doppelt so oft, mindestens 10 Erfolge | 0,50 | verfehlt, 0 gegen 0, nicht entscheidbar |
| D1 ohne Drift nahe dem analytischen Wert (post hoc) | 0,85 | erfüllt, 0,391 gegen 0,405 |
| D2 erfolglose Leben mehrheitlich mit gestiegener Bitzahl (post hoc) | 0,60 | erfüllt, alle |

## Deutung, vorläufig

1. Die 14 gefundenen 2x-Lösungen verlieren im Selbstkopietest ihre Kopierfähigkeit, beide Ausrichtungen geprüft. Sie bestehen nur noch aus der Rechenschleife, etwa `[->++<]`. Das ist ein konkretes Hindernis für die genetische Übernahme dieser Lösungen. Es erklärt aber weder alle möglichen Wege zur Übernahme noch rückwirkend alle Befunde aus Stufe 2b. Ob genetisches 2x und Kopieren in einem Programm vereinbar sind, ist offen. Der Kombinationstest hat nur gezeigt, dass konstruierte Kopierer 2x leichter lernen, nicht dass sie 2x genetisch rechnen.
2. 2x vom Erbgut aus zu lernen ist selten, in der Stichprobe 2 von 2048 Leben, also etwa 0,1 Prozent. Für die 14 Geburtserbgüter ergab die Wiederholung 0 von 896. Bei einer Rate von 0,1 Prozent wäre das mit etwa 41 Prozent Wahrscheinlichkeit zu erwarten. Die Wiederholung liefert also keinen Nachweis erhöhter Lernbarkeit. Ob der ursprüngliche Erfolg überwiegend Zufall war, bleibt offen. Eine Rate über etwa 0,33 Prozent ist nach der Dreierregel unwahrscheinlich.
3. Die bisherige Regel nimmt Verbesserungen und neutrale Änderungen an. Mit ihr erreichen die 2x-Lösungen 3x in 1,7 Prozent der Leben. Vorschläge am unveränderten Programm erreichen bei gleichem Vorschlagsbudget 39 Prozent. Das zeigt eine ungünstige Suchdynamik der Regel. Eine Sackgasse ist damit nicht bewiesen: Dass erfolglose Endprogramme mehr richtige Bits haben, schließt einen späteren Weg zur Lösung nicht aus. Getrennt ist auch noch nicht, ob die Verbesserungen oder die neutralen Änderungen den günstigen Ausgangspunkt verloren gehen lassen.
4. 2x + 1 ist über mehrere Schritte gelegentlich erreichbar (2 Prozent), also nicht unmöglich.
5. Den Trittstein bei gleichem Budget kann man hier nicht beurteilen, weil schon der erste Schritt zu 2x vom Erbgut aus praktisch nie gelingt.

## Grenzen

Ein Seed, ein Checkpoint, 14 Lösungen. D ist post hoc. Die ungünstige Suchdynamik ist nur für den Schritt von 2x zu 3x gezeigt. Ob eine andere Annahmeregel in der Suppe insgesamt besser wäre, ist nicht geprüft.

## Folgerungen für Fassung 4 des Entwurfs, zur Entscheidung

- Annahmeregel des Lerners: zuerst mehrere Regeln vergleichen, nicht eine festlegen (siehe stufe3_lerner_VORHERSAGE.md).
- Verträglichkeit von Rechnen und Kopieren als eigene Messgröße in den Hauptläufen: Anteil der Bänder, deren Erbgut eine Aufgabe löst und kopiert.
- Aufgabenfamilie erst nach diesen beiden Punkten festlegen.
