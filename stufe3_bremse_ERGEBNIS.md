# stufe3_bremse_ERGEBNIS.md

Korrekturhinweis, Fassung 2 vom 24.10.2026 07:57: Die Annäherungszahlen sind jetzt mit Zeitpunkten und Bedingung ausgewiesen, siehe stufe3_abgleich.json. Die Deutung zur Bremsstärke ist als post hoc gekennzeichnet. Zahlen unverändert, Fassung 1 bleibt erhalten.

Geschrieben 23.10.2026 16:37. Vorhersage: stufe3_bremse_VORHERSAGE.md (23.10.2026 13:15). Gerechnet auf dem Hub mit 16 Threads in 104 Minuten. Die Arme brauchten 44, 12 und 0,3 Minuten, die Zielsuche an 26208 Zuständen 48 Minuten. Rohdaten in ursuppe_2b\stufe3_bremse_lauf\bremse_out\bremse.npz, Auswertung mit stufe3_bremse_auswertung.py nach stufe3_bremse_auswertung.json.

## Kurzfassung

Kein Arm findet eine Lösung, nach der Regel gilt deshalb Lesart 3: nur eine begrenzte Aussage. Die Bremse auf 25 Prozent erhält etwas mehr Zielprogramme und lässt den Abstand zu verträglichen Zielen seltener wachsen. Sie bringt aber nicht mehr Annäherung, und der Fortschritt auf dem ursprünglichen Weg sinkt. Die Drift sättigt auch mit Bremse fast vollständig: Am Ende sind 47 statt 49 Bytes verändert.

## Prüfungen

- Arm 100 Prozent gibt endb, maxf, snapf, tsucc, ninc und endo aus stufe3_spur identisch wieder.
- Der Startabstand stimmt für alle 2016 Leben mit stufe3_distanz überein.
- Die Wegvorschläge sind in allen Armen fast gleich häufig (14928, 14935, 14943). Die Vorschlagsfolge ist also gepaart, die kleinen Unterschiede kommen vom Zustand.

## Zahlen je Arm

| Maß | 100 % | 25 % | 0 % |
|---|---|---|---|
| Erfolge | 0 | 0 | 0 |
| Annäherung D ≤ D(0) − 2 (4 Schnappschüsse) | 30 (1,5 %) | 35 (1,7 %) | 6 (0,3 %) |
| Median min D − D(0) | 0 | 0 | 0 |
| min D − D(0) = +1 | 672 | 500 | 44 |
| Median ndist(Ende)/ndist(0) | 0,16 | 0,20 | 1,00 |
| ndist Median bei 1024, 4096, 8192, 16384 | 102, 80, 92, 82 | 241, 132, 102, 103 | 948, 948, 948, 920 |
| ohne Ziel am Ende | 16,8 % | 14,7 % | 0,05 % |
| höchstes f: 0, 1, 2 | 1294, 704, 18 | 1674, 336, 6 | 1995, 21, 0 |
| Bits Mittel Start, Ende | 89,2, 97,03 | 89,2, 97,19 | 89,2, 96,48 |
| angenommene Änderungen, Median | 13089 | 3268 | 0 |
| neutral per Münze abgelehnt, Median | 0 | 11778 | 15882 |
| Wegvorschläge abgelehnt: Bits, Kopie, Münze | 8643, 5066, 0 | 8775, 1104, 4641 | 9454, 0, 5468 |
| Byte-Drift am Ende, Median | 49 | 47 | 0 |

Annäherung heißt hier: irgendwann an einem der 4 Schnappschüsse nach 1024, 4096, 8192 und 16384 Versuchen gilt D ≤ D(0) − 2. In spur2 zählte irgendwann an einem der 16 Schnappschüsse im Abstand von 1024 Versuchen, zusätzlich mit D < h_orig. Der Abgleich (stufe3_abgleich.json) zeigt: Programme und D des 100-%-Arms stimmen an den 4 Zeitpunkten in allen 2016 Leben mit spur2 überein. Aus spur2 ergeben sich bei 16 Zeitpunkten 85 Leben, mit und ohne h_orig-Bedingung, bei 4 Zeitpunkten 30 Leben. Der Unterschied zwischen 85 und 30 kommt also allein von den Zeitpunkten. Viele Annäherungen dauern nur einen Schnappschuss.

## Gepaarte Vergleiche 25 % gegen 100 %

- Erfolge: keine diskordanten Paare, p = 1.
- Annäherung (McNemar): 30 Leben nur bei 25 %, 25 nur bei 100 %, p = 0,59.
- min D (Vorzeichentest): 25 % kleiner in 466 Leben, größer in 296, gleich in 1254, p = 8 · 10⁻¹⁰.
- Bits am Ende: 25 % höher in 439 Leben, niedriger in 332, p = 1,3 · 10⁻⁴.
- Zielerhalt: 25 % höher in 1009 Leben, niedriger in 800, p = 1,0 · 10⁻⁶.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| B0 | Arm 100 % gleich stufe3_spur | 0,95 | erfüllt |
| B1 | 0 Erfolge in allen Armen | 0,85 | erfüllt |
| B2 | Arm 0: Median angenommen höchstens 1 | 0,85 | erfüllt, 0 |
| B3 | Zielerhalt bei 25 % höher und mindestens 0,4 | 0,65 | verfehlt, höher, aber 0,20 |
| B4 | Arm 0: Zielerhalt mindestens 0,9 | 0,75 | erfüllt, 1,00 |
| B5 | Annäherung bei 25 % nicht häufiger als bei 100 % | 0,60 | verfehlt, 35 gegen 30 Leben, Unterschied nicht signifikant |
| B6 | Bits am Ende bei 25 % niedriger | 0,60 | verfehlt, signifikant höher |
| B7 | Annäherung in Arm 0 unter 1 % | 0,75 | erfüllt, 0,3 % |
| B8 | Lesart 2 oder 3 | 0,75 | erfüllt, Lesart 3 |

Teilbedingungen der Lesarten: Mehr Zielerhalt ja. Signifikant mehr Erfolge nein, mehr Annäherung nein, weniger Annäherung nein, weniger Bits nein. Damit gilt weder Lesart 1 noch Lesart 2. In der Vorhersagedatei stand, Lesart 2 und 3 würden notfalls beide berichtet. Nach der Definition von Lesart 3 können sie aber nicht zugleich gelten. Der Satz war überflüssig.

## Deutung, vorläufig

1. Unter diesem Budget hilft die Bremse nicht dabei, Lösungen zu finden. Ob sie bei längerer Suche hilft, ist offen.
2. Der kleinere Abstand bei 25 Prozent (Vorzeichentest) kommt vor allem daher, dass sich die Leben seltener um eine Stelle vom Ziel entfernen (+1: 500 gegen 672 Leben). Echte Annäherung um zwei oder mehr Stellen nimmt nicht signifikant zu. Er spiegelt also eher den Zielerhalt als einen Fortschritt.
3. Die Bremse blockiert neutrale Wegschritte, genau wie das Review gewarnt hatte. 4641 Wegvorschläge scheitern an der Münze, und der Fortschritt f = 1 sinkt von 704 auf 336 Leben. Die Bits leiden darunter nicht, sie liegen sogar etwas höher.
4. Die Bremse auf 25 Prozent verlangsamt die Drift nur, sie hält sie in 16384 Versuchen nicht auf. Nach 1024 Versuchen sind bei 25 Prozent noch 241 statt 102 Zielprogramme übrig, am Ende 103 gegen 82. Post hoc könnte man vermuten, eine stärkere Bremse würde mehr zeigen. Das ist eine nachträgliche Erklärung und kein Grund, die vereinbarte Abbruchgrenze zu verschieben. Die Reihe ist abgeschlossen, siehe stufe3_engpass_ABSCHLUSS.md.
5. Die Entscheidung zwischen Weg 1 und Weg 2 bleibt offen.

## Grenzen

Ein Seed, ein Checkpoint, 50 Bauformen, ein Budget, nur 4 Schnappschüsse für die Zielsuche. Die Annäherungsraten sind klein (30 bis 35 Leben), der McNemar-Test hat entsprechend wenig Macht.
