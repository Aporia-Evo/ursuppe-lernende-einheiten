# Lerner: Test der Annahmeregel (vor dem Pilot, offengelegt)

Stand 18.10.2026. Anlass: Test 3 in Colab (02_stufe2b_tests.ipynb). Mit L = 64 und der Regel im Patch wurden in 3072 Epochen nur die Stufen x und x + 1 gelernt, obwohl jedem Band nur ein Byte zur Lösung fehlte. Im letzten Messabschnitt wurden etwa 30.000 von 32.768 Versuchen angenommen. Vermutung: Die Punktzahl zählt nur exakt richtige Eingaben, kaputte Änderungen verlieren oft nichts, und die Kopie driftet von der Lösung weg.

Prüfung hier mit einem Nachbau des Lerners in numba (BFF-Interpreter wie cubff, gleiche Lösungen, Testgrenze 4096 Schritte). Je Stufe 4 Bänder, je eine Byteänderung von der Lösung entfernt, Budget 3072 mal 64 = 196.608 Versuche wie in Test 3. Der Nachbau ist nicht gegen den GPU-Lauf gegengeprüft, gibt für Regel 0 aber dasselbe Bild (Stufen x und x + 1 gelernt, 2x in 1 von 4 hier gegen 0 von 4 in Colab).

Regeln:
- Regel 0: richtige Eingaben von 16, annehmen wenn nicht schlechter. So steht es im Patch.
- Regel 1: richtige Bits von 128 (8 Bits mal 16 Eingaben), annehmen wenn nicht schlechter.
- Regel 2: richtige Eingaben, annehmen nur wenn besser.
- Regel 3: zuerst richtige Eingaben, bei Gleichstand richtige Bits, annehmen wenn nicht schlechter.
- Regel 4: richtige Bits, annehmen nur wenn besser.

Gelernt (von 4 Bändern je Stufe):

| Stufe | Regel 0 | Regel 1 | Regel 2 | Regel 3 | Regel 4 |
|---|---|---|---|---|---|
| 0: x | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| 1: x+1 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| 2: 2x | 1/4 | 1/4 | 4/4 | 0/4 | 0/4 |
| 3: 3x+1 | 0/4 | 4/4 | 4/4 | 2/4 | 4/4 |
| 4: 5x+3 | 0/4 | 3/4 | 2/4 | 2/4 | 4/4 |
| 5: x² | 0/4 | 0/4 | 4/4 | 0/4 | 0/4 |
| 6: x²+x | 0/4 | 4/4 | 2/4 | 1/4 | 4/4 |
| 7: 2x²+1 | 0/4 | 4/4 | 0/4 | 0/4 | 4/4 |
| zusammen | 9/32 | 24/32 | 24/32 | 13/32 | 24/32 |

Median der Versuche bis zur Lösung (nur gelöste): Regel 0: 171, Regel 1: 2190, Regel 2: 1866, Regel 3: 246, Regel 4: 5586.

Einordnung: Keine Regel ist in diesem Test überall die beste. Regeln 1, 2 und 4 lösen je 24 von 32, aber an verschiedenen Stufen. Der Test prüft nur, ob ein fast fertiges Programm repariert wird. Für Lernen aus beliebigen Programmen zählt außerdem, ob die Regel eine Richtung hat (Bits statt nur exakte Treffer) und ob sie neutrale Änderungen zulässt, damit Plateaus überquert werden können. Beides hat nur Regel 1.

Kosten: In Test 3 dauerte eine Epoche mit L = 64 bei nur 32 Bändern 0,76 s. Die Kosten in voller Größe misst der Pilot.
