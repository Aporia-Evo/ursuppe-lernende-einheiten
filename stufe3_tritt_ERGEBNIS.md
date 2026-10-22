# stufe3_tritt_ERGEBNIS.md

Korrekturhinweis: Fassung 2 nach einem externen Review. Fassung 1 behauptete, die Zwischenstufen rechneten dasselbe wie der Start, die Bitzahl bleibe gleich und Weg 2 sei in dieser Aufgabenfamilie nicht umsetzbar. Gemessen war aber nur, ob eine Zwischenstufe eine der sechs Aufgaben vollständig löst. Ausgaben und Bitwerte der Zwischenstufen wurden nicht erfasst. Die Kurzfassung und die Deutung sind entsprechend eingeschränkt, Zahlen und Vorhersagen bleiben unverändert. Eine Nachmessung folgt in stufe3_nachmessung. Fassung 1 bleibt als frühere Artefaktversion erhalten.

Geschrieben 22.10.2026 14:22. Vorhersage: stufe3_tritt_VORHERSAGE.md. Gerechnet auf dem Hub, 16 Threads, 109 Sekunden. Rohdaten in ursuppe_2b\stufe3_tritt_lauf\tritt_out\tritt.npz.

## Ergebnis (Fassung 2)

Unter den sechs geprüften Aufgaben gab es auf den untersuchten Wegen keine frühe, verbreitete, vollständige Zwischenlösung. x taucht erst eine Änderung vor dem Ziel auf. Ob die früheren Zwischenstufen andere Ausgaben oder höhere Bitwerte haben, ist nicht gemessen. Die x-Löser der x-Nische liegen weiter vom verträglichen 2x entfernt als die Erbgüter der 2x-Nische.

## Teil A: Zwischenstufen der 504 Wege

- 99.5 Prozent aller Zwischenstufen kopieren. Auf diesen Wegen geht die Kopierfähigkeit also fast nie verloren.
- x: Bei allen 504 Erbgütern löst eine kopierfähige Zwischenstufe x. Die erste solche Stufe liegt im Median 6 Änderungen nach dem Start und 1 Änderung vor dem Ziel. Verteilung der Startabstände: 0: 10, 4: 3, 5: 144, 6: 253, 7: 92, 8: 2. Die 10 Fälle mit Abstand 0 sind Erbgüter, die x schon beim Start lösen.
- x + 1: bei 4 Erbgütern.
- 2x schon vor dem gefundenen Ziel: bei 160 Erbgütern (32 Prozent), meist nach 6 von 7 Änderungen. Für sie ist d_sub um eins zu hoch geschätzt.
- 3x, 2x + 1, 4x: bei keinem Erbgut.

## Teil B: x-Löser der x-Nische

- In der x-Nische lösen 1323 Erbgüter x genetisch, 1296 davon kopieren.
- d_sub zum nächsten verträglichen 2x-Programm, 512 gezogene Erbgüter: 7 bei 213, 8 bei 299. Median 8.
- Häufigstes Gerüst: `{[.>{]},]{>.[{`. x entsteht hier, indem der Kopierkopf auf die Ausgabezelle gelenkt wird, nicht durch eine Zählschleife.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| A1 | bei mindestens der Hälfte eine kopierfähige x-Zwischenstufe | 0,60 | erfüllt, alle 504 |
| A2 | erste x-Stufe bei mindestens der Hälfte mindestens 4 Änderungen nach dem Start | 0,60 | erfüllt, Median 6. Die Lesart „mitten auf dem Weg“ trifft aber nicht zu, sie liegt am Ende. |
| A3 | 2x + 1, 3x oder 4x bei weniger als 5 Prozent | 0,75 | erfüllt, 0 |
| B0 | mindestens 512 kopierfähige x-Löser | 0,85 | erfüllt, 1296 |
| B1 | Median d_sub der x-Löser kleiner als 7 | 0,45 | verfehlt, 8 |
| B2 | mindestens 5 Prozent der x-Löser mit d_sub ≤ 2 | 0,30 | verfehlt, 0 |

## Deutung, vorläufig (Fassung 2)

1. Belegt ist nur: Keine frühe Zwischenstufe löst eine der sechs Aufgaben vollständig. Daraus folgt nicht, dass ihre Ausgaben gleich bleiben oder dass sich ihre Bitwerte nicht ändern. Teilweise richtige Ausgaben und steigende Bitwerte sind möglich und nicht geprüft.
2. Die vorhandene x-Nische hilft vermutlich nicht als Trittstein. Ihre Lösungen nutzen einen anderen Mechanismus und liegen weiter vom verträglichen 2x entfernt als das Erbgut der 2x-Nische.
3. Ob Weg 2 möglich ist, bleibt offen. Weg 1 ist eine mögliche Hypothese, aber durch diese Messung noch nicht begründet. Zuerst kommt eine Nachmessung der Ausgaben, der Bitwerte und der tatsächlich erreichbaren Zustände.

## Grenzen

Ein Seed, ein Checkpoint. Geprüft ist nur der Weg zum jeweils nächsten Ziel aus stufe3_distanz und nur sechs Aufgaben. Andere Ziele oder andere Aufgaben könnten Zwischenstufen sichtbar machen.
