# Vorhersage: Funktionsprüfung einer gelernten 2x-Lösung von P1 und echte Lernwege (Offline)

Geschrieben: 20.10.2026 04:56, vor der Rechnung. Anlass: ausreisser_ERGEBNIS.md und Review vom 20.10.2026.

## Aufbau
Lösung: das erste erfolgreiche Leben von P1 aus ausreisser_roh.npz. Daraus die nicht weiter einzeln reduzierbare Änderungsmenge (Zurücksetzen von links, wie bisher), Ergebnis q.
Eingriffe an q, jeweils einzeln und mit Rückkehr zu q: (a) ] an Position 5 wiederherstellen, (b) das neue - auf den Startwert zurücksetzen, (c) jede andere Änderung einzeln zurücksetzen. Gemessen werden die Ausgaben für alle 16 Eingaben.
Ablaufprotokoll von q für x = 0 bis 15 mit derselben Ausführung wie die Suppe: Rücksprünge der großen Schleife, auf welche Zelle - und + wirken und wie oft.
Lernwege: Die ersten 5 erfolgreichen Leben von P1 werden mit ihren bekannten Seeds nachgespielt. Protokolliert wird jede angenommene Änderung mit Lernschritt, Position, altem und neuem Byte und Bits davor und danach. Kontrolle: Das Nachspielen muss dieselbe Endlösung liefern.

## Vorhersagen
FP0 (Kontrolle): Die nachgespielten Leben enden byteweise in denselben Lösungen. P = 0,98
FP1: Mit wiederhergestellter ] an Position 5 löst q 2x nicht mehr. P = 0,95
FP2: Ohne das neue - löst q 2x nicht mehr. P = 0,95
FP3: Im Ablauf von q dreht die große Schleife für jedes x ab 1 genau x-mal. Das - wirkt auf Zelle 0, und es gibt genau zwei + je Durchlauf auf Zelle 1. P = 0,70
FP4: In den 5 Lernwegen ist der Schritt, der 128 Bits erreicht, jeweils die Löschung an Position 5 oder das Einfügen des -. P = 0,70
FP5: Mehr als die Hälfte der angenommenen Änderungen auf den Lernwegen sind neutral (Bits unverändert). P = 0,80
