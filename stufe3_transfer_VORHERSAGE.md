# stufe3_transfer_VORHERSAGE.md

Geschrieben am 28.10.2026 gegen 09:44 Uhr, vor jeder Rechnung dieses Versuchs. Den Anlass gibt ein Review zu stufe3_symmetrie. Zwei Fragen sollen beantwortet werden. Übertragung: Reichen `+` an Stelle 15 und `>` an Stelle 21 im Hintergrund von B aus, damit beide Formen vollständig lösen? Rücknahme: Sind diese beiden Änderungen in einem erfolgreichen Genotyp nötig? Gerechnet wird erst nach Freigabe durch den Nutzer.

## Ausgangsgenome und Ausgangsbytes

- B: der Beinahe-Löser (beinahe_hex). Stelle 14 `a`, 15 `a`, 21 `a`, 42 `>`, 48 `+`, 49 `a`.
- G: das häufigste volle Genom in V0_s22 nach 1024 Epochen (95 Kopien, Hex in zyklus_ergebnis.json, Gruppe V0_s22, Eintrag 0). Stelle 14 `a`, 15 `+`, 21 `>`, 42 `>`, 48 `+`, 49 `a`. G weicht an 9 Stellen von B ab: 15 (`a` zu `+`), 16 (0x61 zu 0x8c), 17 (0x61 zu 0x35), 20 (0x61 zu 0x07), 21 (`a` zu `>`), 22 (0x97 zu 0x46), 23 (0xed zu 0x61), 25 (0x46 zu 0x61) und 27 (0x61 zu 0x87). Befehle sind davon nur 15 und 21. Die übrigen 7 Bytes sind Klasse 11 und als Befehl gleichwertig. Als Daten könnten sie trotzdem eine Rolle spielen.

Die Stellen 42 und 48 bleiben in allen Varianten unverändert.

## Varianten

Übertragung, Ausgang B:
1. B, Kontrolle
2. B mit `+` an 15
3. B mit `>` an 21
4. B mit beiden

Rücknahme, Ausgang G:
5. G, Kontrolle
6. G mit Stelle 15 zurück auf `a`
7. G mit Stelle 21 zurück auf `a`
8. G mit beiden zurück

## Messung (wie stufe3_zyklus und stufe3_symmetrie, ohne Suppe)

Für jede Variante: k auf allen 16 Eingaben, selfrep1 mit 9 Partnerseeds, echtes Produkt mit 9 Partnern (Rauschbänder mit den Seeds 1 bis 8 sowie N), Erhalt des Auslösers, k des Produkts, Spiegelbeziehung, Rückkehr mit 8 frischen Partnern (Seeds 101 bis 108).

Bedingung für den Wettstreit: Variante 4 und ihr Produkt haben beide k = 16, die Rückkehr gelingt, der Auslöser bleibt erhalten, und selfrep1 mit Seed 4242 ist ≥ 5. Nur dann läuft der Wettstreit wie D_ohne: Variante 4 statt V gegen N, Startzustände s21 bis s23, Seeds 31 bis 33, gleiche Platzverteilung, 256 Epochen, L = 0, ohne Punktmutation.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| T1 | B-Kontrolle: k = 15, Produkt k = 15, Rückkehr gelingt | 0,95 |
| T2 | Variante 2 und Variante 3 erfüllen einzeln die Bedingung nicht | 0,75 |
| T3 | Variante 4 erfüllt die Bedingung | 0,60 |
| T4 | Variante 8 (beides zurückgenommen) erfüllt die Bedingung nicht | 0,75 |
| T5 | Varianten 6 und 7 (je eine Rücknahme) erfüllen die Bedingung beide nicht | 0,55 |
| T6 | Nur falls der Wettstreit läuft: Die Familie aus Variante 4 und ihrem Produkt ist nach 256 Epochen in 3 von 3 Seeds größer als die Familie aus N und Zwilling | 0,65 |
| T7 | Nur falls der Wettstreit läuft: Die gelaufenen Auslösungen je Genom liegen für beide Formen über 0,95 | 0,75 |

Begründung zu T3: Nur 15 und 21 sind Befehle. Wenn die 7 übrigen Bytes nur als Füllung dienen, sollte Variante 4 sich wie G verhalten.

## Grenzen

Ein einzelner Hintergrund (B) und ein einzelner erfolgreicher Genotyp (G). Ein Sieg im Wettstreit zeigt den Mechanismus für diesen Eingriff, über die Häufigkeit in der Suppe sagt er nichts.
