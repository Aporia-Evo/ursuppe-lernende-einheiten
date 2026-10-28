# stufe3_vererbungstest2_VORHERSAGE.md

Geschrieben am 28.10.2026 gegen 13:51 Uhr, vor der Rechnung. Anlass ist das Review zu stufe3_vererbungstest (Commit a8c9f3e). Gerechnet wird erst nach Freigabe durch den Nutzer.

## Änderungen am Werkzeug (vererbung.py, Fassung 2; Fassung 1 bleibt als vererbung_fassung1.py erhalten)

1. Alle verschiedenen Produkte werden weiterverfolgt, nicht nur das des ersten Partners. Das sind höchstens 64 Formen.
2. Neue Einstufungen mit Vorrang vor allen anderen:
   - Gibt eine Form mit verschiedenen Partnern verschiedene Produkte: „partnerabhängig – Vererbung nicht abschließend bestimmt“.
   - Bleibt der Auslöser in einer Interaktion nicht erhalten: „Auslöser verändert – nicht bestimmt“.
   - Kehrt das Ausgangsgenom innerhalb von 4 Schritten nicht zurück: „keine Rückkehr innerhalb von 4 Schritten“, statt bisher „kein Zyklus“. Tritt die Folge in eine schon gesehene andere Form ein, wird das getrennt vermerkt.
3. Die Kopierkontrolle wird für jede Form getrennt angezeigt: selfrep1 mit Seed 4242 sowie die Angabe, ob alle Formen ≥ 5 erreichen. In die Einstufung geht sie nicht ein.
4. Die Einzelersetzungen werden zusätzlich direkt ab B geprüft. Alle 16320 werden gebildet, danach werden die vollen und kopierenden Varianten getestet.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| X1 | B, V, N, T4 und G erhalten dieselbe Einstufung wie in Fassung 1 | 0,90 |
| X2 | Die 27 Einzelschritt-Löser ab N bleiben alle „einseitig“ | 0,90 |
| X3 | Ab B gibt es genau 27 volle, kopierende Einzelersetzungen, mit denselben Stellen und Werten wie ab N | 0,70 |
| X4 | Alle vollen, kopierenden Einzelersetzungen ab B sind „einseitig“ | 0,80 |
| X5 | Die 120 häufigsten Genome erhalten dieselbe Einstufung wie in Fassung 1. Es gibt keine „partnerabhängig“ und keine „keine Rückkehr“ | 0,80 |

Begründung zu X3: Laut stufe3_wettstreit Teil C haben N und B dieselben Zählungen (27 volle kopierende Varianten). Dass es dieselben Varianten sind, wurde dort nicht geprüft.

## Danach (nicht Teil dieser Freigabe)

Ein Herkunftsprotokoll im Treiber, so wie im Review beschrieben. Erfasst werden beide Beteiligten und ihre Genome vor und nach jeder Interaktion, Punktmutationen als eigene Ereignisse und individuelle Kennungen, die weder vom Platz noch vom Genom abhängen. Der Zufallsstrom bleibt unberührt, das prüft ein Gleichheitsvergleich mit ausgeschalteter Protokollierung. Dafür gibt es eine eigene Vorhersage. Die Aufgabe für den Lernversuch lege ich erst danach fest, und nur dann, wenn es für sie eine funktionserhaltende Lösung als positive Kontrolle gibt.
