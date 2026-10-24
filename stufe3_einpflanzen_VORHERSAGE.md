# stufe3_einpflanzen_VORHERSAGE.md

Geschrieben 24.10.2026 08:37, vor jeder Rechnung. Neue Versuchsreihe nach dem Abschluss der Engpassreihe (stufe3_engpass_ABSCHLUSS.md).

Frage, eng gefasst nach dem Review vom 24.10.: Können ausgewählte verträgliche 2x-Lösungen sich nach einem festgelegten Einsetzen in die 2x-Nische erhalten oder vermehren? Weder für Weg 1 noch gegen bessere Lerner wird daraus vorab eine Entscheidung abgeleitet.

## Bewertung des Reviews

Ich übernehme alle vier Punkte.
1. Die Deutung wird enger gefasst. Überleben zeigt nur, dass diese Programme unter diesen Bedingungen bestehen können. Verschwinden schließt nicht aus, dass ein Lerner andere, konkurrenzfähigere Lösungen finden könnte. Zufälliges Aussterben bei wenigen Exemplaren ist möglich.
2. Den Neustart habe ich im Code nachgeprüft (soup3.py Zeilen 379 bis 391): `--resume` lädt nur die Genome, und alle Plätze gelten als neu geboren. Der Versuch ist deshalb ein Neustart aus den Genomen von AF 768, für alle Arme gleich.
3. Die Maße heißen nicht Familienüberleben. Getrennt gezählt werden genetische 2x-Leistung, das exakte eingesetzte Genom und die Kopierfähigkeit.
4. Erhalt und Ausbreitung werden getrennt ausgewertet, mit dem Häufigkeitsverlauf.

Zwei eigene Änderungen:
- Einlaufphase: Direkt nach dem Neustart haben die Lernenden ihren Lernstand verloren. Ein genetischer Löser hätte dann einen Vorteil, den es im laufenden Betrieb nicht gibt. Deshalb laufen nach dem Neustart zuerst 64 Epochen ohne Einsetzen. Erst danach wird eingesetzt, und der volle Zustand mit Arbeitskopien wird für alle Arme übernommen.
- Kontrolle: Statt S0 setze ich als Kontrolle das Elterngenom jedes Kandidaten ein, also das echte AF-768-Genom vor dem Einbau des Bausteins. Der Unterschied zwischen den Armen ist dann allein die 2x-Lösung. S0 würde zusätzlich messen, wie es einem ganz anderen Programm ergeht.

## Methode

Ein Treiberskript stufe3_einpflanzen.py verwendet die njit-Funktionen aus soup3.py unverändert und bildet die Hauptschleife von main() nach. Es kann einen vollständigen Zustand speichern und laden (soup, prev, pheno, pscore, pmask, passed) und an einer festen Epoche Programme an festen Plätzen einsetzen. soup3.py selbst bleibt unverändert.

Prüfung vor den Armen: Der Treiber ohne Einsetzen muss nach 4 Epochen byteweise dasselbe Genom-Array ergeben wie soup3.py mit `--resume` aus derselben Datei, gleiche Parameter.

Parameter wie AF (stufe3_vorlauf/AF/params.json): 5 Nischen, side 128, levels 0,1,2,8,9, learn 256, steps 4096, cnp 0,05, p_succ 1,0, p_base 0,3, select exact, mit skip.

Ablauf je Fortsetzungsseed s: Neustart aus ck_AF_768, 64 Epochen Einlauf, Zustand speichern. Danach je Arm: Zustand laden, an 8 festen Plätzen der 2x-Nische einsetzen, 512 Epochen weiter. Die Plätze sind zufällig gestreut, mit festem Zufallsgenerator, und in allen Armen gleich. Da Zustand und Seed gleich sind, unterscheiden sich die Arme nur durch die eingesetzten Programme.

Kandidaten: 4 Zielprogramme aus stufe3_distanz (best, 504 gültige), ausgewählt mit np.random.default_rng(2410). Jeder wird vor dem Lauf geprüft: löst 2x auf allen 16 Eingaben und selfrep1 ≥ 5.

Arme:
- Hauptbedingung: 4 Kandidaten × (Kandidat, Elterngenom) × 8 Kopien × Seeds 1 und 2, also 16 Läufe.
- Ergänzung: die ersten 2 Kandidaten × (Kandidat, Elterngenom) × 1 und 64 Kopien × Seed 1, also 8 Läufe.

Gemessen alle 8 Epochen in der 2x-Nische:
- G2x: Zahl der Genome, die 2x auf allen 16 Eingaben ohne Lernen lösen.
- Exakt: Zahl der Genome, die dem eingesetzten Programm byteweise gleichen.
- Kopie: Anteil mit selfrep1 ≥ 5 unter den G2x-Genomen, höchstens 256 davon geprüft.
- Bestehensquote der Dreierprüfung und Anteil voller Phänotyp-Löser, wie im task_log.
Dazu Genom-Schnappschüsse der Nische 64, 128, 256 und 512 Epochen nach dem Einsetzen.

Vorab im Code nachgeprüft: Ein Phänotyp mit 128 Bits lernt nicht weiter (Zeile 310), und ein voller 16-von-16-Löser besteht die Dreierprüfung immer. Er bekommt damit p_succ = 1 statt p_base = 0,3. Den gleichen Vorteil haben aber auch Lernende, deren Phänotyp besteht.

Abbruchregel für das Budget: Nach dem Einlauf von Seed 1 wird die Zeit je Epoche gemessen. Liegt die Hochrechnung für alle 24 Läufe über 12 Stunden, entfällt Seed 2 der Hauptbedingung. Das wird dann als Nachtrag vermerkt.

Ort: Hub. Zeitbedarf unbekannt. Lokal brauchte AF mit 4 Threads 12 Sekunden je Epoche.

## Lesarten, Hauptbedingung (8 Kopien, 8 Kandidatenläufe)

- Erhalt: G2x > 0 nach 512 Epochen in mindestens 6 von 8 Kandidatenläufen.
- Ausbreitung: zusätzlich G2x > 8 nach 512 Epochen in mindestens 5 von 8, und G2x nach 512 Epochen größer als nach 64.
- Verlust: G2x = 0 nach 512 Epochen in mindestens 6 von 8.
- Sonst: gemischt.
In den Elternläufen wird G2x als Hintergrund berichtet.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| E0 | Treiber ohne Einsetzen byteweise gleich soup3.py --resume nach 4 Epochen | 0,95 |
| E1 | Bestehensquote der 2x-Nische am Ende des Einlaufs zwischen 0,0015 und 0,004 (AF 768: 0,0029) | 0,70 |
| E2 | Erhalt nach der Lesart | 0,65 |
| E3 | Ausbreitung nach der Lesart | 0,50 |
| E4 | Elternläufe: G2x nach 512 Epochen höchstens 1 in allen 8 | 0,85 |
| E5 | Das exakte Genom hält sich in weniger Kandidatenläufen als G2x > 0 | 0,60 |
| E6 | Kopieranteil unter G2x nach 512 Epochen mindestens 0,8, gemittelt über Kandidatenläufe mit G2x > 0 | 0,60 |
| E7 | Ergänzung 1 Kopie: G2x = 0 nach 512 Epochen in mindestens 1 von 2 Kandidatenläufen | 0,60 |
| E8 | Ergänzung 64 Kopien: G2x > 64 nach 512 Epochen in beiden Kandidatenläufen | 0,55 |

## Grenzen

- Ein Checkpoint. Die Fortsetzungsseeds sind Wiederholungen in derselben Ausgangspopulation.
- Nur 4 Kandidaten, alle aus der Bauformenfamilie von stufe3_distanz.
- Keine Abstammungsverfolgung. G2x kann auch Löser enthalten, die unabhängig entstanden sind. Die Elternläufe schätzen diesen Hintergrund.
