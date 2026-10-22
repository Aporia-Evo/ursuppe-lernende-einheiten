# Pilot 2b: Vorhersage, Fassung 3. Fassung 2 und Fassung 1 festgelegt 18.10.2026, 11:07 Uhr, Europe/Berlin)

Der Pilot ist ein offengelegter Vorlauf und zählt nicht als Ergebnis. Er dient der Kalibrierung von Epochenzahl, Seedzahl, L und Leiter für die Hauptläufe.

Verfahren: wie in stufe2b_ENTWURF.md. Je 1 Seed (Seed 1) mit L = 0, L = 4 und L = 16, je 4096 Epochen, Colab T4.

Vorhersagen:
- Q1: Eine Epoche mit L = 16 dauert mindestens fünfmal so lange wie mit L = 0. P = 0,80
- Q2: Die Stufen x und x + 1 werden in allen drei Läufen gelöst (an der Kopie bewertet). P = 0,70
- Q3: x² wird in keinem der drei Läufe gelöst. P = 0,85
- Q4: Der Anteil an Selbstkopierern laut Detektor bleibt in allen drei Läufen am Ende über 10 %. P = 0,75

Falls der Code vor dem Pilot noch geändert werden muss, kommt eine neue Fassung dieser Datei mit Begründung. Diese Fassung bleibt erhalten.

## Fassung 2 (18.10.2026, 12:27 Uhr)

Geändert ist nur die Lernregel (siehe stufe2b_ENTWURF.md, Fassung 2). Die Vorhersagen Q1 bis Q4 bleiben unverändert. Sie wurden vor der Änderung gestellt und werden nicht nachträglich angepasst.

Vorwissen, das seit Fassung 1 dazugekommen ist und in den Vorhersagen nicht steckt: In Test 3 dauerte eine Epoche mit L = 64 bei 32 Bändern 0,76 s, mit L = 0 0,002 s. In voller Größe mit L = 0 sind es 0,108 s. Die Zeitmessung mit L = 4 und L = 16 im nächsten Testnotebook fällt schon unter Q1 und wird dort ausgewertet.

## Fassung 3 (18.10.2026, 13:21 Uhr)

Die Vorhersagen Q1 bis Q4 bleiben unverändert.

Q1 ist durch die Tempo-Messung vor dem Pilot schon entschieden: Mit Patch Fassung 3 dauert eine Epoche bei L = 16 1,57 s, bei L = 0 0,052 s, Faktor 30. Ohne Abkürzung waren es 3,83 s gegen 0,105 s. Q1 gilt damit als erfüllt. Die Messung lag zeitlich nach der Vorhersage und vor dem Pilot.

Geändert seit Fassung 2, alles vor dem Pilot:
- Patch Fassung 3: exakte Abkürzung beim Lernen (Test 7: mit und ohne Abkürzung gleiche Suppe und gleiches Log), Detektor auf Stichprobe, Zeitmessung pro Abschnitt.
- Patch Fassung 4: Die Stichprobe des Detektors nahm jedes 16. Band und traf damit nur die Startkopierer (95 % statt rund 50 % zu Beginn). Jetzt Platz j mal 40503 modulo Nischengröße, gerade und ungerade gemischt.

Genaue Laufparameter des Pilots: 8 Nischen zu 128 x 128, cnp 0,05, p_succ 1,0, p_base 0,3, Testgrenze 4096 Schritte, Kopierer-Start, Seed 1, je 4096 Epochen mit L = 0, L = 4 und L = 16. Log alle 64 Epochen. Detektor alle 1024 Epochen auf 1024 Bändern je Nische. Gelöst heißt: mindestens 10 % der Nische voll richtig (16 von 16) an zwei aufeinanderfolgenden Logpunkten, bewertet an der Arbeitskopie. Für Q4 zählt der Detektorwert bei Epoche 4096.

Fortsetzen nach Verbindungsabbruch: Die Arbeitskopien werden nicht gespeichert. Nach einem Fortsetzen gelten alle Bänder als neu geboren, das Gelernte ist weg. Das wird im Ergebnis vermerkt.
