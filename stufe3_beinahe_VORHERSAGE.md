# stufe3_beinahe_VORHERSAGE.md

Geschrieben am 27.10.2026 gegen 06:00 Uhr, vor jeder Rechnung des Versuchs. Vorschlag und Auswahlregel stammen von Astra, Review vom 27.10. Gestartet wird erst nach Freigabe durch den Nutzer.

## Frage

Wird aus einem tatsächlich entstandenen Beinahe-Löser in der 2x+1-Nische eine vollständige, kopierfähige genetische Lösung? Bleibt eine vollständige Lösung erhalten oder breitet sie sich aus? Und wie wirkt dabei das Lernen: begünstigt es die genetische Lösung oder verdeckt es sie?

## Programme (geprüft vor dem Schreiben dieser Datei, beinahe_auswahl.json)

- Beinahe-Löser B: Auswahl nach Astras Regel aus K256_s11, n4_1024 (stufe3_nische3). Er gibt für x = 1 bis 15 genau 2x+1 aus, für x = 0 eine 0. Er kommt 563-mal vor, ohne Gleichstand, und hat selfrep1 = 64. Hex: 7b5b2e3e7b5d3c5b2d3e2b2b3c5d616161617b1b616197ed61467261f92beb6161eb61f96172616161463e071b7b358c2b615d3c2b2b3e2d5b3c5d7b3e2e5b7b
- Vervollständigte Variante V: B mit Stelle 14 von `a` auf `>` gesetzt. Sie löst 2x+1 auf allen 16 Eingaben und hat selfrep1 = 64 mit Seed 4242 und mit 8 weiteren Partnerseeds (1 bis 8). V ist künstlich erzeugt.

## Methode

Treiber stufe3_beinahe.py, abgeleitet von stufe3_nische3.py mit denselben njit-Funktionen aus soup3.py. Die Parameter sind wie in AF. Nische 4 ist die 2x+1-Nische (Stufe 9).

Gleichheitsprüfungen vor den Armen:
1. Treiber gegen soup3.py --resume nach 4 Epochen, für L = 256 und für L = 0.
2. Treiber mit voller Zusatzprotokollierung gegen Treiber ohne Protokollierung nach 16 Epochen aus einem eingesetzten Zustand. Beide müssen byteweise gleich sein.

Ablauf je Seed: Neustart aus ck_AF_768, 64 Epochen Einlauf mit L = 256, Speichern des vollständigen Zustands einschließlich Arbeitskopien, Bitwerten und Masken. Alle 4 Arme eines Seeds laden denselben Zustand. Dann werden 8 Kopien des jeweiligen Programms in Nische 4 eingesetzt, an den Plätzen 4 · 16384 + kandidaten.npz["plaetze"][:8], und es laufen 1024 Epochen.

Seeds: 21, 22, 23, 24. Sie sind bisher nicht verwendet. 1 bis 5 sind reserviert, 1, 2, 11 bis 14, 101 und 9201 wurden schon benutzt.

Arme je Seed:
- B256: B mit L = 256
- B0: B mit L = 0
- V256: V mit L = 256
- V0: V mit L = 0
Zusammen 16 Arme.

Unmittelbare Erfassung in Nische 4, jede Epoche nach der Mutation und nach der Interaktion: Für jeden Platz, dessen Genom sich in dieser Phase geändert hat, wird geprüft, ob er jetzt 2x+1 auf allen 16 Eingaben genetisch löst. Jeder Übergang von „kein Löser“ zu „Löser“ wird protokolliert:
- Epoche, Phase (Mutation oder Interaktion) und Platz,
- Linienmarke,
- selfrep1,
- ob das neue Genom byteweise schon unter den Lösern vorhanden war, die vor dieser Phase in Nische 4 standen.
Ein Übergang zu einem dort noch nicht vorhandenen Genom gilt als „neu“. Hex-Werte der ersten 500 verschiedenen neuen Genome werden gespeichert.

Linienmarke, eine Annäherung ohne echte Abstammungsverfolgung: Eingesetzte Plätze erhalten die Marke 1. Bei einer Interaktion übernimmt ein geändertes Genom die Marke des Partners, wenn es dem früheren Partnergenom näher ist als seinem eigenen früheren Genom (Hamming-Abstand). Sonst behält es seine eigene Marke. Partner außerhalb von Nische 4 haben die Marke 0. Mutation ändert die Marke nicht. Aussagen „aus der eingesetzten Linie“ gelten nur im Sinne dieser Marke.

Alle 8 Epochen gemessen in Nische 4:
- G21: genetische 2x+1-Löser auf allen 16 Eingaben,
- der Anteil Kopierender unter höchstens 256 davon und daraus die geschätzte Zahl kopierender Löser G21k,
- die Zahl markierter Plätze und markierter Löser,
- die exakte Zahl von B und V,
- die Bestehensquote und die Zahl voller Phänotyp-Löser.
Genom-Schnappschüsse von Nische 4 nach 256, 512, 768 und 1024 Epochen.

Dauer: Die L = 0-Arme brauchen Minuten, die L = 256-Arme etwa 3 Stunden, mit Protokollierung vermutlich etwas mehr. Bei 4 parallel sind das zusammen 6 bis 8 Stunden. Abbruchregel: Ergibt die Hochrechnung nach dem ersten Einlauf mehr als 12 Stunden, fällt Seed 24 weg. Das wird als Nachtrag vermerkt.

## Lesarten, je Arm

Alle verlangen Kopierfähigkeit.
- Entstehung: In einem B-Arm wird mindestens ein neuer genetischer 2x+1-Löser mit selfrep1 ≥ 5 protokolliert.
- Erhalt: G21k > 0 nach 1024 Epochen.
- Ausbreitung: G21k ≥ 1000 nach 1024 Epochen.
- Wirkung des Lernens: Für jeden Seed wird G21k nach 1024 Epochen in B256 mit B0 verglichen, ebenso V256 mit V0. „Lernen hemmt“ gilt, wenn L = 0 in mindestens 3 von 4 Seeds höher liegt. „Lernen fördert“ gilt, wenn L = 256 in mindestens 3 von 4 Seeds höher liegt. Sonst ist es unentschieden.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| E0 | Beide Gleichheitsprüfungen bestanden | 0,90 |
| E1 | V0: Ausbreitung in mindestens 3 von 4 | 0,75 |
| E2 | V256: Ausbreitung in mindestens 3 von 4 | 0,60 |
| E3 | B0: Entstehung in mindestens 3 von 4 | 0,70 |
| E4 | B256: Entstehung in mindestens 3 von 4 | 0,60 |
| E5 | Bei B „Lernen hemmt“ | 0,55 |
| E6 | B0: markierte Plätze nach 1024 Epochen mindestens 1000 in mindestens 3 von 4 | 0,70 |
| E7 | B256: Bestehensquote in Nische 4 nach 1024 Epochen mindestens 0,8 in mindestens 3 von 4 | 0,70 |

Begründung zu E3 und E5: Ohne Lernen besteht B die Dreierprüfung mit etwa C(15,3)/C(16,3) = 0,81. Eine vollständige Lösung besteht immer, ihr Vorteil ist also klein, aber vorhanden. Mit Lernen kann die Arbeitskopie von B die fehlende Eingabe leicht nachlernen. Dann hätte die genetische Lösung kaum noch einen Vorteil.

## Grenzen

Ein Checkpoint, ein Beinahe-Löser aus einem Arm, 4 Seeds aus derselben Ausgangspopulation. Die Linienmarke ist eine Näherung. „Neu“ heißt nur: in Nische 4 vor dieser Phase nicht vorhanden. Zuwanderung aus anderen Nischen ist möglich, aber wenig wahrscheinlich, weil sie zu Beginn keine 2x+1-Löser enthalten.


## Nachtrag 1 (27.10.2026, 10:50 Uhr, vor dem Start geschrieben)

Der Hub wurde am 27.10. zurückgesetzt. Das Home-Verzeichnis war leer, und numba fehlte. Methode, Parameter und Vorhersagen bleiben unverändert. Ich habe die Dateien neu hochgeladen und geprüft:

- ck_AF_768.npy: in 4 Stücken hochgeladen und auf dem Hub zusammengesetzt, sha256 127ffc5c19989683 (gleich der lokalen Kopie in stufe3_distanz_lauf), 5243008 Byte
- soup3.py bb9d2fa32e61, stufe3_beinahe.py fc6c406f52c3, beinahe_auswahl.json ba46410de834, kandidaten.npz 9a395f1466c7 (sha256-Präfixe, identisch zu lokal)
- numba 0.68.0 mit pip --user neu installiert, numpy 2.1.3 (System). Die Gleichheitsprüfungen gegen soup3.py laufen auf demselben Hub mit denselben Versionen.

Die Hub-Maschine war beim Start unbelastet (Last 0,08). Es wird mit voller Last gerechnet, so wie geplant (4 Prozesse mit je 4 Threads).

## Nachtrag 2 (27.10.2026, 11:16 Uhr, vor dem lokalen Start geschrieben)

Der Hub-Lauf wurde um 10:42 Uhr gestartet. Die Gleichheitsprüfungen waren bestanden: Treiber gegen soup3 --resume, je 0 abweichende Zeilen bei L = 256 und L = 0. Auch die Protokollierung war geprüft, mit gleichem Zustand und 0 Ereignissen in den 16 Testepochen. Gemessen wurden 2,39 s je Epoche, hochgerechnet 6,43 h. Seit etwa 10:55 Uhr war ide3 von hier aus nicht mehr erreichbar (Proxy 502), für den Nutzer im Browser aber schon. Der Nutzer geht davon aus, dass der Betreiber externe Zugriffe gezielt unterbindet. Der Hub-Lauf wird deshalb abgebrochen. Er wird als abgebrochener Lauf vermerkt, seine Daten werden nicht ausgewertet.

Neu gerechnet wird alles lokal in C:\Users\joach\Documents\ursuppe_2b\stufe3_beinahe_lauf, mit demselben Treiber, denselben Seeds 21 bis 24, denselben Armen, Parametern, Lesarten und Vorhersagen. Die Gleichheitsprüfungen laufen lokal erneut, und E0 bezieht sich auf diese lokalen Prüfungen. Lokale Versionen: numba 0.68.0, numpy 2.4.6, 16 logische Kerne, 4 Prozesse mit je 4 Threads. sha256-Präfixe der Eingaben: beinahe_auswahl.json ba46410de834c0d1, ck_AF_768.npy 127ffc5c19989683, kandidaten.npz 9a395f1466c7f895, soup3.py bb9d2fa32e61b0cf, stufe3_beinahe.py fc6c406f52c31973. Die 12-Stunden-Regel gilt unverändert: Ist die Hochrechnung größer als 12 h, entfällt Seed 24.

## Nachtrag 3 (27.10.2026, 11:29 Uhr, vor dem Start der Arme geschrieben)

Lokale Prüfungen: Treiber gegen soup3 --resume, je 0 abweichende Zeilen bei L = 256 und L = 0. Protokollierung: gleicher Zustand, 0 Ereignisse in 16 Testepochen. Damit ist E0 erfüllt. Die 0 Ereignisse bedeuten, dass der Test nur zeigt, dass die Protokollierung den Lauf nicht verändert. Ob die Ereignisse richtig erfasst werden, prüfe ich in der Auswertung. Dort vergleiche ich die Ereignisliste mit den Zählungen, die alle 8 Epochen gemacht werden.

Einlauf s21 lokal: 4,81 s je Epoche bei 16 Threads, Hochrechnung 12,92 h. Nach der Abbruchregel fällt Seed 24 weg. Es laufen also 12 Arme mit den Seeds 21, 22 und 23.

Die Vorhersagen nannten die Schwelle „mindestens 3 von 4“. Sie wurde vor dem Wegfall festgelegt. Ich lege jetzt vor jedem Armergebnis fest: Es gilt „3 von 3“. Die absolute Zahl 3 bleibt also gleich, und die Regel wird damit strenger. Das betrifft E1 bis E7 und die Lesarten „Lernen hemmt“ und „Lernen fördert“. Die Wahrscheinlichkeiten bleiben unverändert stehen, sie gelten aber für 4 Seeds. Zusätzlich berichte ich für jede Lesart die Zählung „x von 3“. Ein Ergebnis von 2 von 3 nenne ich gemischt und nicht erfüllt.
