# stufe3_transfer_ERGEBNIS.md

Geschrieben am 28.10.2026 gegen 09:57 Uhr. Die Vorhersage steht in stufe3_transfer_VORHERSAGE.md. Das Skript stufe3_transfer.py lief lokal in 125 s. Rohausgabe in stufe3_beinahe_lauf: transfer/pruefung.json, transfer/T_ohne_s31 bis s33 (json, npz) und transfer_log.txt.

Korrekturhinweis (Fassung 2, 28.10.2026, nach Review): Drei Aussagen sind enger gefasst. (1) V und T4 unterscheiden sich genetisch an den Stellen 14, 15 und 21, nicht nur in der Spiegelform. (2) „Mindestens zwei Änderungen von B nötig“ ist nicht gezeigt. Gezeigt ist nur, dass diese beiden Änderungen zusammen genügen und einzeln nicht. (3) Die beidseitige Funktion ist keine allgemeine notwendige Bedingung. Neu ist außerdem ein Abschnitt zur Literatur. Fassung 1 bleibt als stufe3_transfer_ERGEBNIS_fassung1.md erhalten.

## Hauptbefund

Zwei Befehlsänderungen an B genügen für eine vollständige Lösung, deren Spiegelform ebenfalls vollständig löst: `+` an Stelle 15 und `>` an Stelle 21. Diese Variante heißt hier T4. Im Wettstreit unter genau den Bedingungen, unter denen V gegen N verlor, gewinnt T4 in allen 3 Seeds. Nach 256 Epochen zählt die Familie aus T4 und Spiegelform 15729 bis 15858 Genome, die Familie aus N und Zwilling noch 10 bis 33.

Der gezielte Eingriff stützt damit die Erklärung über den Vermehrungszyklus. V und T4 unterscheiden sich genetisch an drei Stellen: 14, 15 und 21. Beide Ausgangsformen bestehen alle Eingaben. Ihre Produkte unterscheiden sich in der Aufgabenleistung stark: Bei V löst die Spiegelform 0 von 16, bei T4 löst sie 16 von 16. V verliert, T4 gewinnt, bei gleicher Paarung, Prüfreihenfolge, Platzverteilung und gleichem Gegner. Zusammen mit den Interaktionsdaten stützt das die Erklärung. Andere Auswirkungen der drei Änderungen sind damit nicht ausgeschlossen.

Auch die Einzeländerungen sind aufschlussreich. Eine Änderung kann das Ausgangsprogramm verbessern und zugleich die Aufgabenleistung seiner Nachkommen zerstören. Ein kurzer Weg, der für ein einzelnes Programm oder einen Lerner günstig ist, muss deshalb kein günstiger Weg für die sich vermehrende Population sein. Ob die beiden Zwischenvarianten im Wettbewerb tatsächlich benachteiligt sind, wurde allerdings nicht eigens gemessen. `>` an 21 allein macht B vollständig (k = 16), die Spiegelform löst dann aber nichts (k = 0). Das ist derselbe einseitige Fall wie bei V. `+` an 15 allein lässt B beim Nullfall (k = 15), und die Spiegelform löst nichts. Bei G ist es umgekehrt. Nimmt man nur 15 zurück, bleibt G vollständig, die Spiegelform fällt aber auf 0. Nimmt man nur 21 zurück, wird G zum Nullfall, die Spiegelform fällt auf 0. Nimmt man beide zurück, löst G in beiden Formen wieder 15 von 16 wie B. Im Hintergrund von B und G sind beide Änderungen nötig und zusammen hinreichend, damit beide Formen vollständig lösen. Die übrigen 7 Unterschiede zwischen G und B (Klasse 11) spielen für diese Messung keine Rolle.

## Funktionsprüfung

| Variante | k | k Produkt | Produkt ist Spiegelform | Rückkehr | Auslöser erhalten | selfrep1 (4242) | Bedingung |
|---|---|---|---|---|---|---|---|
| 1_B | 15 | 15 | ja | 8/8 | ja | 64 | nein |
| 2_B_plus15 | 15 | 0 | ja | 8/8 | ja | 64 | nein |
| 3_B_gr21 | 16 | 0 | ja | 8/8 | ja | 64 | nein |
| 4_B_beide | 16 | 16 | ja | 8/8 | ja | 64 | ja |
| 5_G | 16 | 16 | ja | 8/8 | ja | 64 | ja |
| 6_G_15zurueck | 16 | 0 | ja | 8/8 | ja | 64 | nein |
| 7_G_21zurueck | 15 | 0 | ja | 8/8 | ja | 64 | nein |
| 8_G_beide_zurueck | 15 | 15 | ja | 8/8 | ja | 64 | nein |

Das Produkt war bei allen Varianten bei allen 9 geprüften Partnern gleich. Alle Varianten haben selfrep1 = 64 mit allen 9 Partnerseeds.

## Wettstreit T4 gegen N, ohne Punktmutation

| Seed | Familie T4, Epoche 128 | Familie N, Epoche 128 | Familie T4, Ende | Familie N, Ende | kopierend voll, Ende (geschätzt) | kopierend Nullfall, Ende (geschätzt) | gelaufene Auslösungen T4 / Spiegelform | gelaufene Auslösungen N / Zwilling |
|---|---|---|---|---|---|---|---|---|
| s31 | 15539 | 379 | 15729 | 20 | 15729 | 20 | 1.000 / 1.000 | 0.867 / 0.869 |
| s32 | 15477 | 361 | 15781 | 10 | 15781 | 10 | 1.000 / 1.000 | 0.867 / 0.870 |
| s33 | 15281 | 592 | 15858 | 33 | 15858 | 33 | 1.000 / 1.000 | 0.867 / 0.869 |

Auch bei T4 wird der Partner jedes Mal zur Spiegelform des Auslösers. Das galt für alle erfassten Interaktionen mit T4 oder seiner Spiegelform als Auslöser.

Abbildung stufe3_transfer_vergleich.png: links V gegen N aus stufe3_wettstreit (D_ohne), rechts T4 gegen N, jeweils 3 Seeds, Familie gleich Original plus Spiegelform.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| T1 | B-Kontrolle: k = 15, Produkt k = 15, Rückkehr gelingt | 0,95 | erfüllt |
| T2 | Varianten 2 und 3 erfüllen die Bedingung einzeln nicht | 0,75 | erfüllt |
| T3 | Variante 4 erfüllt die Bedingung | 0,60 | erfüllt |
| T4 | Variante 8 erfüllt die Bedingung nicht | 0,75 | erfüllt |
| T5 | Varianten 6 und 7 erfüllen die Bedingung beide nicht | 0,55 | erfüllt |
| T6 | Familie T4 nach 256 Epochen größer als Familie N, 3 von 3 | 0,65 | erfüllt (3 von 3) |
| T7 | Gelaufene Auslösungen beider Formen von T4 über 0,95 | 0,75 | erfüllt (1,000 / 1,000 in allen Seeds) |

7 von 7 sind erfüllt, nach den Wahrscheinlichkeiten erwartet waren etwa 5.

## Einordnung

1. Belastbar ist: T4, das in beiden Formen vollständig löst, gewinnt unter den geprüften Bedingungen. V, das nur einseitig löst, verliert. Eine allgemeine notwendige Bedingung für genetischen Erfolg ist die beidseitige Funktion damit nicht.
2. Gezeigt ist, dass die beiden Änderungen an 15 und 21 zusammen genügen und einzeln nicht. Eine Mindestzahl von Änderungen ab B ist damit nicht gezeigt. Dafür müsste man auch die Produkte aller vollständigen Einzelschritt-Löser prüfen. Ausgangspunkt wären die 27 Einzelersetzungen aus stufe3_wettstreit Teil C, die N oder B zu einem kopierenden vollen Löser machen. Das ist nicht gerechnet.
3. Dass vollständige Lösungen oft entstehen und fast immer wieder verschwinden, ließe sich so erklären: Einseitige Löser wie V entstehen leicht und verlieren dann. Geprüft ist das für die Suppe nicht.
4. Der Befund aus stufe3_weg21 (3 Befehlsänderungen von k0, typisch `>`, `+`, `>` im Füllbereich) passt dazu. Geprüft habe ich das nicht.

## Literatur (Nachtrag, 28.10.2026)

Ich habe drei Arbeiten im Volltext nach den Stichworten reverse, palindrome, mirror, complement und alternat durchsucht und zwei Websuchen gemacht.

- Agüera y Arcas et al. 2024 (arXiv 2406.19108, Computational Life) beschreiben in BFF Replikatoren, die sich rückwärts kopieren. Ein Palindrom wird dabei trotzdem richtig kopiert. In ihrer Fallstudie entsteht zuerst ein umgekehrter Replikator, der dann wieder einen direkten erzeugt, und direkte und umgekehrte Schleifen teilen viele Zeichen. Das Kopieren in umgekehrter Richtung und der Wechsel zwischen direkter und umgekehrter Form sind in BFF also bekannt. Unsere Zwillinge, bei denen nur der Bereich 10 bis 53 umgedreht ist, sind eine Ausprägung davon.
- Cicala et al. 2026 (arXiv 2607.09211) untersuchen die Koevolution von Selbstkopie und Aufgabenlösen in Z80-Suppen mit Aufgabennischen. Sie verwenden dasselbe Prinzip wie wir: Wer die Aufgabe löst, interagiert mit höherer Wahrscheinlichkeit. Zu umgekehrten oder gespiegelten Kopien und ihrer Aufgabenleistung habe ich im Text nichts gefunden.
- In „BFF: Simple explanations for complex phenomena“ (arXiv 2607.01483) habe ich dazu ebenfalls nichts gefunden.

Damit stehen zwei Fragen getrennt. Die Spiegelvermehrung selbst ist bekannt. Dass sie die Erhaltung einer zusätzlich erworbenen Aufgabenleistung bestimmt, weil die Spiegelform die Aufgabe anders löst, habe ich in diesen drei Arbeiten nicht gefunden. Neu ist das damit nicht belegt. Die Suche war schmal und hat zum Beispiel Avida und Tierra nicht abgedeckt.

## Grenzen

Ein Hintergrund (B), ein erfolgreicher Genotyp (G), ein Gegner (N). Die Läufe hatten keine Punktmutation, kein Lernen und dauerten 256 Epochen. „Nötig“ gilt nur für diese beiden Hintergründe. Andere Genome könnten die Funktion beider Formen auf anderem Weg erreichen.
