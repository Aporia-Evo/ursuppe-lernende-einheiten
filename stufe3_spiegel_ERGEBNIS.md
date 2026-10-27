# stufe3_spiegel_ERGEBNIS.md

Geschrieben 25.10.2026 21:53. Vorhersage: stufe3_spiegel_VORHERSAGE.md (25.10.2026 abends). Lokal gerechnet in 6 Sekunden mit stufe3_spiegel.py. Ergebnis in stufe3_spiegel_lauf\stufe3_spiegel_ergebnis.json.

## Kurzfassung

Die umgedrehte Bausteinkopie `]<++>-[<` an den Stellen 50 bis 57 ist keine Besonderheit der 2x+1-Löser. Sie steckt in Tausenden Genomen aller Kandidatenarme, in Nische 3 wie in Nische 4. Ihre Zahl entspricht ungefähr der Zahl zugewanderter 2x-Kopierer. In den Elternarmen fehlt sie ganz. Sie ist also ein allgemeines Merkmal der Nachfahren des eingesetzten Kandidaten. Für 2x+1 ist sie bei 3 von 5 untersuchten Programmen nicht nötig. Die +1 kommt aus einzelnen `>` und `+` im Füllbereich, die zusätzlich zum vorderen 2x-Baustein wirken. Meine Vermutung aus der Nachauswertung 3, hier entstehe eine neue Leistung durch umgedrehte Verdopplung, trifft deshalb nicht zu.

## Teil A, Ausschaltversuche

In der Spalte Füllbereich sind nicht druckbare Bytes als · dargestellt.

Je Arm das häufigste kopierfähige 2x+1-Genom. Alle Varianten kopieren weiter (selfrep1 = 64).

| Arm | Füllbereich, Stellen 14 bis 49 | ohne vorderen Baustein | ohne hinteres Stück | einzeln ausgeschaltete Füllbefehle, die 2x+1 zerstören |
|---|---|---|---|---|
| K0_s14 | `aaaa{a+a>aîaaa·>E·aëaùa¥·aaa·aa{a+Ñ=` | andere | andere | 22_>→andere, 29_>→andere, 47_+→andere |
| K256_s11 | `·aaa{·3+aa>ar+ùaëaaëaùara>aa+3·{aaa·` | andere | 2x+1 | 24_>→andere, 27_+→andere, 39_>→andere, 42_+→andere |
| K256_s12 | `a··a>aaaaaaá+aùaëaaëaùaa>aaxaaa{aa>a` | andere | andere | 18_>→andere, 26_+→andere, 38_>→andere, 48_>→andere |
| K256_s13 | `aaa+{aaaß·ÂaaPù[ëaaëaùaaaa­aaaa>aa+a` | andere | 2x+1 | 17_+→2x, 29_[→andere, 45_>→2x, 48_+→andere |
| K256_s14 | `aaaa8a+aaaa>·r+aëaaëaùa·>aaaa+aÍaaa·` | andere | 2x+1 | 25_>→andere, 28_+→andere, 38_>→andere, 43_+→andere |

- Ohne vorderen Baustein liefern alle 5 eine konstante oder fast konstante Ausgabe (1 oder 0).
- Ohne das hintere Stück rechnen K256_s11, s13 und s14 weiter 2x+1. Bei K0_s14 entsteht 2x mit Ausnahme von x = 0 (Ausgabe 1), bei K256_s12 2x+1 mit Ausnahme von x = 0 (Ausgabe 0). Dort wirkt das Stück also mit, wenigstens für x = 0.
- Werden einzelne `>` oder `+` im Füllbereich ausgeschaltet, entstehen meist Ausgaben wie 2x oder 2x+2 mit Abweichungen bei x = 0. Diese Befehle tragen also die +1.

## Teil B, Häufigkeit des Stücks (Befehlsklassen an den Stellen 50 bis 57)

| Arm | Nische 3 nach 256 | nach 1024 | Nische 4 nach 256 | nach 1024 |
|---|---|---|---|---|
| E256_s11 | 0 | 0 | 0 | 0 |
| E256_s12 | 0 | 0 | 0 | 0 |
| E256_s13 | 0 | 0 | 0 | 0 |
| E256_s14 | 0 | 0 | 0 | 0 |
| K0_s11 | 345 | 4595 | 295 | 7831 |
| K0_s12 | 526 | 4046 | 516 | 7666 |
| K0_s13 | 2241 | 4144 | 2291 | 4395 |
| K0_s14 | 1977 | 3989 | 2054 | 6835 |
| K256_s11 | 397 | 7115 | 1056 | 15306 |
| K256_s12 | 1273 | 7280 | 3649 | 15497 |
| K256_s13 | 2800 | 7312 | 8863 | 15452 |
| K256_s14 | 2294 | 7111 | 6956 | 15450 |

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| S1 | ohne hinteres Stück bei allen 5 nicht mehr 2x+1 | 0,75 | verfehlt, 3 von 5 rechnen weiter 2x+1 |
| S2 | ohne vorderen Baustein bei allen 5 nicht mehr 2x+1 | 0,80 | erfüllt |
| S3 | ohne hinteres Stück mindestens 3 von 5 genau 2x | 0,50 | verfehlt, keines genau 2x |
| S4 | Stück in Nische 3 in mindestens 2 von 8 K-Armen | 0,50 | erfüllt, in allen 8, jeweils Tausende |
| S5 | Nische 4, Anstieg von 256 zu 1024 in allen 4 K256 | 0,70 | erfüllt |
| S6 | E256 ohne das Stück | 0,90 | erfüllt |

## Deutung, vorläufig

1. Die kopierfähigen genetischen 2x+1-Löser sind 2x-Kopierer aus der eingesetzten Linie mit wenigen zusätzlichen `>` und `+` im Füllbereich. Es ist eine kleine Erweiterung des vorhandenen Bausteins, keine neue Struktur.
2. Das umgedrehte Stück entsteht in der eingesetzten Linie nach dem Einsetzen und verbreitet sich mit ihr. Wie es entsteht, ist nicht geprüft, vermutlich beim Kopieren. In AF 768 kommt es nicht vor (stufe3_nische3_nach3b.json).
3. Damit ist die Darstellung in meinem Chatbericht zur Nachauswertung 3 überholt: Dort hatte ich eine Verdopplung mit Umkehrung als mögliche Quelle der neuen Leistung genannt. Den Abschnitt Nachauswertung 3 im Bericht zu stufe3_nische3 schreibe ich deshalb ohne diese Deutung und verweise auf hier.

## Grenzen

Nur je ein Programm pro Arm. Ausschalten durch `a` kann Nebenwirkungen haben. Teil B misst Häufigkeiten, keine Abstammung. Die 2x-Nische wurde in stufe3_nische3 nicht gespeichert, die Häufigkeit dort ist unbekannt.
