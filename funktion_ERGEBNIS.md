# Ergebnis: Funktionsprüfung einer gelernten 2x-Lösung von P1 und echte Lernwege (Offline)

Vorhersage: funktion_VORHERSAGE.md, vor der Rechnung geschrieben. Gerechnet am 20.10.2026, Sekunden.
Hinweis zur Ausführung: Die Prüfungen laufen mit einer Kopie der Ausführungsfunktion aus soup2b_lern.py, die aus demselben Quelltext neu übersetzt wurde, weil der numba-Cache nicht ladbar war. Sie ist auf 200 Zufallsbändern bandgleich mit dem Original. Das Ablaufprotokoll ist für alle 16 Eingaben bandgleich mit der Ausführung.

## Zwei Korrekturen am Verfahren
1. Nachspielen: Der erste Versuch ergab andere Endlösungen. Grund: In der Lernschleife steht c[np.random.randint(64)] = np.random.randint(256). Python wertet die rechte Seite zuerst aus, gezogen wird also zuerst der Wert und dann die Position. Mit dieser Reihenfolge ergeben alle 5 nachgespielten Leben byteweise dieselben Endlösungen. Für die Ergebnisse früherer Rechnungen spielt die Reihenfolge keine Rolle, beide Ziehungen sind gleichverteilt.
2. Reduktion: Ein einzelner Durchlauf des Zurücksetzens von links erreicht nicht immer einen Fixpunkt. Bei der ersten Lösung blieb so eine überflüssige Änderung an Position 0 stehen. Alle Mengen hier sind deshalb bis zum Fixpunkt reduziert ("nicht weiter einzeln reduzierbar"). Das garantiert nicht die kleinste Menge. ausreisser_ERGEBNIS.md ist entsprechend als Fassung 2 korrigiert.

## Lösung q und Eingriffe
q = {[.>····+·········+············<···,······-········]·······{>.[{
q unterscheidet sich von P1 in 6 Bytes: 4 { zu Füllbyte, 5 ] zu Füllbyte, 20 . zu Füllbyte, 21 } zu Füllbyte, 42 } zu -, 45 + zu Füllbyte.
Jede Änderung einzeln zurückgenommen, danach wieder q:
  Position 4 · zurück zu {: 2 von 16 richtig, Ausgaben [0, 26, 26, 26, 26] ...
  Position 5 · zurück zu ]: 2 von 16 richtig, Ausgaben [0, 2, 2, 2, 2] ...
  Position 20 · zurück zu .: 1 von 16 richtig, Ausgaben [0, 162, 162, 162, 162] ...
  Position 21 · zurück zu }: 2 von 16 richtig, Ausgaben [0, 2, 133, 133, 133] ...
  Position 42 - zurück zu }: 1 von 16 richtig, Ausgaben [0, 131, 132, 133, 134] ...
  Position 45 · zurück zu +: 1 von 16 richtig, Ausgaben [0, 162, 162, 162, 162] ...
FP1 (mit ] an Position 5 nicht mehr 2x, P 0,95): eingetroffen, 2 von 16. FP2 (ohne das neue - nicht mehr 2x, P 0,95): eingetroffen, 1 von 16. Jede der 6 Änderungen ist einzeln nötig.

## Ablauf von q
Mit gelöschter ] an Position 5 paart sich die [ an Position 1 mit der ] an Position 51. Für jedes x von 1 bis 15 läuft der Schleifenkörper genau x-mal (x - 1 Rücksprünge von 51 nach 1). Das - wirkt x-mal auf Zelle 0 (Eingabe), das + 2x-mal auf Zelle 1 (Ausgabe), andere Zellen werden von + und - nicht berührt. Bei x = 0 überspringt die [ die Schleife.
FP3 (Schleife x-mal, - auf Zelle 0, zwei + je Durchlauf auf Zelle 1, P 0,70): eingetroffen.

## Echte Lernwege (5 nachgespielte Leben)
Leben 29: 457 angenommene Änderungen, davon 454 neutral. Verbessernd: Schritt 27 Position 5 ] zu · (97 auf 99 Bits); Schritt 427 Position 42 · zu - (99 auf 125 Bits); Schritt 511 Position 4 { zu · (125 auf 128 Bits). Nicht weiter reduzierbare Menge: 4 { zu ·, 5 ] zu ·, 20 . zu ·, 21 } zu ·, 42 } zu -, 45 + zu ·.
Leben 32: 470 angenommene Änderungen, davon 466 neutral. Verbessernd: Schritt 11 Position 5 ] zu · (97 auf 98 Bits); Schritt 41 Position 20 . zu · (98 auf 99 Bits); Schritt 47 Position 49 · zu ] (99 auf 100 Bits); Schritt 567 Position 37 · zu - (100 auf 128 Bits). Nicht weiter reduzierbare Menge: 5 ] zu ·, 37 · zu -, 42 } zu ·, 45 + zu ·.
Leben 129: 746 angenommene Änderungen, davon 745 neutral. Verbessernd: Schritt 813 Position 59 · zu ] (97 auf 128 Bits). Nicht weiter reduzierbare Menge: 2 . zu ·, 5 ] zu ·, 20 . zu ·, 31 < zu ·, 32 · zu <, 35 , zu -, 45 + zu ·.
Leben 136: 801 angenommene Änderungen, davon 799 neutral. Verbessernd: Schritt 463 Position 30 · zu ] (97 auf 99 Bits); Schritt 876 Position 27 + zu · (99 auf 128 Bits). Nicht weiter reduzierbare Menge: 5 ] zu ·, 19 · zu <, 26 · zu -, 30 · zu ].
Leben 137: 549 angenommene Änderungen, davon 548 neutral. Verbessernd: Schritt 600 Position 37 · zu ] (97 auf 128 Bits). Nicht weiter reduzierbare Menge: 5 ] zu ·, 23 · zu <, 27 · zu -, 31 < zu ·, 35 , zu ·, 37 · zu ].
FP0 (gleiche Endlösungen, P 0,98): eingetroffen, aber erst nach der Korrektur der Ziehungsreihenfolge.
FP4 (letzter Schritt ist die Löschung an 5 oder das neue -, P 0,70): nicht eingetroffen, nur in 1 von 5 Leben. Die Löschung an Position 5 geschieht in allen 5 Leben, meist früh und neutral oder mit 1 bis 2 Bits Gewinn. Der letzte Schritt ist das Bauteil, das als letztes fehlt: das -, eine neue ], ein entferntes { oder +.
FP5 (mehr als die Hälfte neutral, P 0,80): eingetroffen, 99 % bis 100 % der angenommenen Änderungen sind neutral.
In zwei Leben (136, 137) entsteht eine andere Schleife: Statt der ] an Position 51 schließt eine neu eingefügte ] an Position 30 bzw. 37 die Schleife, dazu kommen ein neues < und ein neues -. Gemeinsam ist allen 5 Wegen die Löschung der ] an Position 5 und ein neues -.

## Lesart
Für dieses Programm ist die Funktionsweise geprüft. Eine Schleife ab Position 1 mit den vorhandenen Bauteilen > und zweimal + ergibt mit einem neuen - und einem passenden Rücksprung eine Verdopplung. Die Klammer an Position 5 muss dafür weg. Die Lernwege bestehen fast nur aus neutralen Schritten. Die wenigen Bit-Gewinne kommen am Ende, wenn das letzte fehlende Bauteil hinzukommt. Das passt dazu, dass der blinde Zufallsweg scheitert: Die Regel lässt neutrale Schritte zu und verwirft Schritte, die Bits kosten. So bleiben die vorhandenen Bauteile erhalten. Diese Erklärung bleibt eine Lesart, gezeigt ist sie nur für dieses Programm.
Zur evolutionären Deutung (Review vom 20.10.2026): Dass die Lernbarkeit zwischen zwei Generationen wechselt, schließt einen Selektionsvorteil der Linie nicht aus. Die günstige Struktur bleibt über das zweimalige Umdrehen erhalten. Ob sie sich ausbreitet, hängt vom Fortpflanzungserfolg über den ganzen Wechsel ab. Die Rückwärtskopie allein erklärt die gleichbleibende Population nicht.
Vorbehalte: ein Programm, 5 nachgespielte Leben.
