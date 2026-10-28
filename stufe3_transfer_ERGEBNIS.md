# stufe3_transfer_ERGEBNIS.md

Geschrieben am 28.10.2026 gegen 09:57 Uhr. Die Vorhersage steht in stufe3_transfer_VORHERSAGE.md. Das Skript stufe3_transfer.py lief lokal in 125 s. Rohausgabe in stufe3_beinahe_lauf: transfer/pruefung.json, transfer/T_ohne_s31 bis s33 (json, npz) und transfer_log.txt.

## Hauptbefund

Zwei Befehlsänderungen an B genügen für eine vollständige Lösung, deren Spiegelform ebenfalls vollständig löst: `+` an Stelle 15 und `>` an Stelle 21. Diese Variante heißt hier T4. Im Wettstreit unter genau den Bedingungen, unter denen V gegen N verlor, gewinnt T4 in allen 3 Seeds. Nach 256 Epochen zählt die Familie aus T4 und Spiegelform 15729 bis 15858 Genome, die Familie aus N und Zwilling noch 10 bis 33.

Der gezielte Eingriff stützt damit die Erklärung über den Vermehrungszyklus. Der Unterschied zwischen V und T4 liegt allein in der Spiegelform. Beide Ausgangsformen lösen 16 von 16. Die Spiegelform von V löst 0 von 16, die von T4 löst 16 von 16. V verliert, T4 gewinnt. Paarung, Prüfreihenfolge, Plätze und Gegner waren dabei gleich.

Auch die Einzeländerungen sind aufschlussreich. `>` an 21 allein macht B vollständig (k = 16), die Spiegelform löst dann aber nichts (k = 0). Das ist derselbe einseitige Fall wie bei V. `+` an 15 allein lässt B beim Nullfall (k = 15), und die Spiegelform löst nichts. Bei G ist es umgekehrt. Nimmt man nur 15 zurück, bleibt G vollständig, die Spiegelform fällt aber auf 0. Nimmt man nur 21 zurück, wird G zum Nullfall, die Spiegelform fällt auf 0. Nimmt man beide zurück, löst G in beiden Formen wieder 15 von 16 wie B. Im Hintergrund von B und G sind beide Änderungen nötig und zusammen hinreichend, damit beide Formen vollständig lösen. Die übrigen 7 Unterschiede zwischen G und B (Klasse 11) spielen für diese Messung keine Rolle.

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

1. In diesem Aufbau ist die Spiegelform die entscheidende Größe für den Erfolg einer vollständigen Lösung gegen den Nullfall. Das zeigen die gepaarten Wettstreite V gegen N und T4 gegen N. Beide Kandidaten lösen in der Ausgangsform vollständig, sie unterscheiden sich in der Spiegelform, und das Ergebnis kehrt sich um.
2. Für die Reihe heißt das: Ein genetischer Erfolg verlangt hier eine Lösung, die in beiden Formen des Vermehrungszyklus funktioniert. Von B aus sind das mindestens zwei passende Befehlsänderungen. Mit einer Änderung lässt sich nur eine der beiden Formen vervollständigen. Damit lässt sich auch erklären, warum vollständige Lösungen oft entstehen und fast immer wieder verschwinden: Eine einzelne Mutation erzeugt leicht einen einseitigen Löser wie V, der dann verliert.
3. Der frühere Befund aus stufe3_weg21, wonach 3 Befehlsänderungen von k0 genügen und typischerweise `>`, `+` und `>` im Füllbereich liegen, passt dazu. Geprüft habe ich das nicht.
4. Offen bleibt die Literaturfrage, ob dieser Mechanismus in BFF-Suppen schon beschrieben ist.

## Grenzen

Ein Hintergrund (B), ein erfolgreicher Genotyp (G), ein Gegner (N). Die Läufe hatten keine Punktmutation, kein Lernen und dauerten 256 Epochen. „Nötig“ gilt nur für diese beiden Hintergründe. Andere Genome könnten die Funktion beider Formen auf anderem Weg erreichen.
