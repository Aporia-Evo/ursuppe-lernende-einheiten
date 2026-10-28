# stufe3_vererbungstest2_ERGEBNIS.md

Geschrieben am 28.10.2026 gegen 13:54 Uhr. Die Vorhersage steht in stufe3_vererbungstest2_VORHERSAGE.md. Gerechnet wurde mit vererbung.py in Fassung 2 und dem Ablaufskript stufe3_vererbungstest2.py, lokal in 6 s. Die Rohausgabe liegt in stufe3_beinahe_lauf: vererbungstest2_ergebnis.json und vererbungstest2_log.txt.

## Ergebnis

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| X1 | B, V, N, T4 und G haben dieselbe Einstufung wie in Fassung 1 | 0,90 | erfüllt |
| X2 | Die 27 Einzelschritt-Löser ab N bleiben „einseitig“ | 0,90 | erfüllt (27 von 27) |
| X3 | Ab B gibt es genau 27 volle, kopierende Einzelersetzungen, an denselben Stellen und mit denselben Werten wie ab N | 0,70 | erfüllt: `>` an 14 bis 28, `[` an 30 bis 41 |
| X4 | Alle vollen, kopierenden Einzelersetzungen ab B sind „einseitig“ | 0,80 | erfüllt (27 von 27) |
| X5 | Die 120 häufigen Genome haben dieselbe Einstufung, ohne „partnerabhängig“ und ohne „keine Rückkehr“ | 0,80 | erfüllt (0 Abweichungen) |

Weitere Werte:
- Von den 16320 Einzelersetzungen ab B lösen 277 die Aufgabe vollständig. 27 davon kopieren (selfrep1 ≥ 5), 250 nicht.
- Bei allen 120 häufigen Genomen erreicht jede Form im Zyklus selfrep1 ≥ 5.
- Kein geprüftes Genom ist partnerabhängig.
- Bei keinem geprüften Genom wurde der Auslöser verändert.

Damit ist die Aussage aus stufe3_vererbungstest für B direkt geprüft und gilt nicht mehr nur über N: Mit einer einzigen Ersetzung gibt es ab B keinen vollen, kopierenden Löser, der die Aufgabe in beiden Formen vererbt. Die bisherigen Einstufungen bleiben unter den strengeren Regeln von Fassung 2 bestehen.

## Grenzen

Geprüft sind 9 Rauschpartner je Generation und höchstens 4 Schritte. „Vererbt voll“ heißt nur: Unter diesen Partnern bleibt die volle Leistung über den gemessenen Zyklus erhalten.
