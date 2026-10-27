# stufe3_weg21_VORHERSAGE.md

Geschrieben 27.10.2026 05:37, vor jeder Rechnung. Freigabe durch den Nutzer am 27.10. Vorschlag von Astra nach der Nachrechnung von stufe3_spiegel. Offline, ohne neuen Suppenlauf.

## Fragen

1. Wie viele Befehlsänderungen gegenüber dem eingesetzten Kandidaten k0 braucht ein kopierfähiger genetischer 2x+1-Löser mindestens, und welche?
2. Gibt es von k0 aus eine Reihenfolge dieser Änderungen, bei der jeder Zwischenstand kopiert? Gibt es eine, bei der die 2x+1-Bits nie fallen? Und eine, bei der jeder Zwischenstand weiter 2x löst?

## Methode

Programme: das häufigste kopierfähige 2x+1-Genom je Arm aus stufe3_nische3_nach3.json, also K256_s11 bis s14 und K0_s14, 5 Programme.

Änderungsmenge je Programm: alle Stellen, an denen sich die Befehlsklasse gegenüber k0 unterscheidet (10 Befehle, NUL, Rest). Stellen, an denen nur ein wirkungsloses Byte gegen ein anderes getauscht ist, bleiben auf dem Wert von k0.

Schritt 1: Ist k0 mit allen Klassenänderungen 2x+1-Löser und kopiert er (full16 Stufe 9, selfrep1 ≥ 5)? Wenn nicht, werden zusätzlich die übrigen Byteunterschiede übernommen, und das wird vermerkt.

Schritt 2: Alle Teilmengen der Änderungsmenge werden auf k0 angewandt. Gemessen werden 2x+1 auf allen 16 Eingaben, 2x auf allen 16 Eingaben, die 2x+1-Bits (score_bits16, Stufe 9) und selfrep1 für alle Teilmengen, die 2x+1 lösen. Ergebnis sind die kleinste Größe einer Teilmenge mit 2x+1 und Kopie, die Zahl solcher kleinsten Teilmengen und deren Stellen.

Schritt 3: Für jede kleinste Teilmenge M werden alle Reihenfolgen geprüft, also alle Ketten im Teilmengenverband von M. Gefragt ist, ob es eine Kette gibt, bei der jeder Zwischenstand kopiert, eine, bei der die 2x+1-Bits nicht fallen, eine, bei der beides gilt, und eine, bei der jeder Zwischenstand 2x löst. Für die Kopierprüfung wird selfrep1 für alle Teilmengen von M bestimmt.

Ort: lokal.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| W0 | k0 mit allen Klassenänderungen löst 2x+1 und kopiert, bei allen 5 | 0,80 |
| W1 | Kleinste Änderungszahl höchstens 4 bei allen 5 | 0,70 |
| W2 | Median der kleinsten Änderungszahl höchstens 2 | 0,40 |
| W3 | Bei allen 5 gibt es eine Reihenfolge mit Kopie in jedem Zwischenstand | 0,80 |
| W4 | Bei mindestens 3 der 5 gibt es eine Reihenfolge mit Kopie und nicht fallenden 2x+1-Bits | 0,60 |
| W5 | Bei mindestens 1 der 5 gibt es eine Reihenfolge, bei der alle Zwischenstände 2x lösen | 0,40 |

## Grenzen

Nur 5 Programme, nur Wege über die Klassenänderungen dieser Programme. Andere Lösungen und Wege bleiben ungeprüft. Ob die Suppe einen solchen Weg tatsächlich geht, sagt die Prüfung nicht.
