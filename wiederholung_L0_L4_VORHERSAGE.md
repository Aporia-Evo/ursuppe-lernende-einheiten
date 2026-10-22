# Wiederholung L = 0 gegen L = 4 auf x + 1: Vorhersage (festgelegt 18.10.2026, 21:27 Uhr, Europe/Berlin)

Frage: Hält der im Pilot gesehene Effekt (L = 4 löst x + 1 deutlich früher als L = 0) über mehrere Seeds? Vorschlag aus einer anderen Sitzung des Nutzers.

Verfahren: soup2b_lern.py (numba-Nachbau mit Lerner, Bit-Regel, nicht schlechter, exakte Abkürzung; geprüft: mit und ohne Abkürzung gleiche Suppe und gleiches Log). Nur 2 Nischen zu 128 x 128 mit den Stufen x und x + 1, um Rechenzeit zu sparen. Sonst wie im Pilot: cnp 0,05, Test mit 3 Eingaben, 1,0 oder 0,3, Testgrenze 4096, Kopierer-Start. Seeds 1 bis 5, je L = 0 und L = 4, je 4096 Epochen, Log alle 64 Epochen.

Abweichung vom Pilot, vorab benannt: Mit 2 statt 8 Nischen kommt ein Partner aus der ganzen Suppe zur Hälfte aus der anderen Nische (im Pilot zu 7/8). Die Nische x + 1 bekommt also seltener Bänder aus der Nische x. Die Zeiten sind deshalb nicht direkt mit dem Pilot vergleichbar.

Hauptgröße: Epoche, ab der x + 1 gelöst ist (mindestens 10 % voll richtig an der Arbeitskopie an zwei aufeinanderfolgenden Logpunkten). Nicht gelöst bis 4096 zählt als später als jede gelöste Zeit. Vergleich je Seed (gleicher Seed, gleiche Startsuppe).

Vorhersagen:
- R1: In mindestens 4 von 5 Seeds löst L = 4 x + 1 früher als L = 0. P = 0,75
- R2: Der Median des Verhältnisses (Zeit L = 0 durch Zeit L = 4) über die Seeds, in denen beide lösen, ist mindestens 1,5. P = 0,60
- R3: L = 0 löst x + 1 bis 4096 in mindestens 4 von 5 Seeds. P = 0,60
- R4: Bei L = 4 liegt am Ende in der Nische x + 1 der Anteil voll richtig am Band bei mindestens der Hälfte des Anteils an der Kopie, in mindestens 4 von 5 Seeds (kein starker Verdeckungseffekt bei L = 4). P = 0,60

Auswertung: Vorzeichentest einseitig über die 5 Seeds für R1 (5 von 5 ergibt p = 0,031, 4 von 5 p = 0,19). Mit 5 Seeds ist nur ein großer Effekt nachweisbar.
