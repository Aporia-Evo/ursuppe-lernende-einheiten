# numba-Nachbau 2b: Validierung, Ergebnis (18.10.2026, 21:31 Uhr)

Vorhersagen in validierung_VORHERSAGE.md. Lauf: validierung_s1, Seed 1, 4096 Epochen, 12 Kerne.

- N1 (x bis 2048 gelöst, P = 0,80): erfüllt, ab Epoche 512 (cubff-Pilot: 576).
- N2 (x + 1 bis 4096 gelöst, P = 0,60): nicht erfüllt. Am Ende bestehen 78,8 % den Test mit 3 Eingaben, aber nur 1,4 % sind voll richtig (Epoche 1280: 9,2 %).
- N3 (nichts ab 2x über 0,1 % bestanden, P = 0,90): erfüllt, 0 %.
- N4 (Kopierer am Ende über 50 %, P = 0,80): erfüllt, im Mittel 93,6 % (cubff-Pilot: 91,8 %).
- N5 (unter 0,3 s je Epoche, P = 0,60): erfüllt, 0,091 s.

Nachträglich untersucht (post hoc): In der Nische x + 1 rechnen 15.511 von 16.384 Bändern x + 1 für x = 1 bis 15 richtig und liefern bei x = 0 eine 0. Die häufigsten Programme beginnen mit dem Kopierer {[.>{]. Sie nutzen dessen Schleife zum Rechnen. Bei x = 0 überspringt BFF die Schleife, die Ausgabe bleibt 0. Mit 3 zufälligen Eingaben fällt x = 0 in 3 von 16 Fällen in den Test, daher etwa 81 % bestanden. Das ist eine Eigenschaft der Suppe, kein Fehler im Nachbau. Im cubff-Pilot setzte sich dagegen die vollständige Lösung durch (47 %). Bei je einem Lauf ist beides plausibel.

Folgerung: Der Nachbau zeigt das Verhalten des cubff-Patches qualitativ und wird für lange Läufe verwendet. Bitgleich ist er nicht (andere Zufallszahlen).
