# kombi_VORHERSAGE.md

Geschrieben: 21.10.2026, 09:58 Uhr (Europe/Berlin), vor jeder Rechnung. Anlass: mitschnitt2_ERGEBNIS.md und das Review vom 21.10.2026.

## Hauptfrage

Lässt sich aus vorhandenen N-Programmen ein weiterhin kopierfähiger Kandidat konstruieren, der ihren frühen Vorteil bei x + 1 erhält und zugleich eine höhere Lernwahrscheinlichkeit für 2x besitzt?

Die Konstruktion ist ausdrücklich explorativ. Ein positives Ergebnis zeigt nur, dass es eine solche Kombination gibt. Es zeigt nicht, dass sie von selbst entsteht, sich in der Suppe hält oder zu einer genetischen 2x-Lösung führt.

## Material (feste Regel)

- N-Programme: die jeweils ersten 16 Bänder der Gruppe N in der x + 1-Nische aus abloesung_proben.npz, Seeds 2 bis 5, also 64 Programme.
- F-Programme: die jeweils ersten 16 Bänder der Gruppe F in der x + 1-Nische aus derselben Datei, Seeds 2 bis 5, also 64 Programme.
- Startkopierer-Vorlage: {[.>{]···]{>.[{, das sind die Stellen 0 bis 5 und 58 bis 63.

## Konstruktion

1. Je F-Programm werden die Stellen 6 bis 57 bestimmt, an denen ein Befehlsbyte steht. Erwartet werden die beiden '+'.
2. Für jedes Paar aus N und F desselben Seeds werden diese Befehlsbytes an dieselben Stellen in N übertragen. Variante gespiegelt: an die Stellen 63 − p, weil die Nachkommen meist rückwärts kopiert sind.
3. Ein Kandidat ist ungültig, wenn in N an einer Zielstelle schon ein Befehlsbyte steht. Ungültige werden gezählt.
4. Umfang: 16 N × 16 F × 2 Varianten × 4 Seeds = höchstens 2048 Kandidaten. Weitere Kandidaten werden nicht gebaut.

## Phase 1: Erkundung (Zufall Seed 5150)

- x + 1: 64 Leben je Kandidat. Gemessen wird die Bestehenswahrscheinlichkeit nach 0 und 256 Versuchen, mit dem Lerncode aus abloesung_lauf.py. Dieselben Leben bekommt auch das Eltern-N.
- 2x: 64 Leben je Kandidat mit lifetimes2 aus lernbar.py, 2560 Versuche, Seed 5150.
- Auswahl für Phase 2: Kandidaten mit Bestehen nach 256 Versuchen mindestens Eltern-N minus 0,05 und mindestens einem 2x-Treffer. Gereiht wird nach 2x-Treffern, bei Gleichstand nach Bestehen. Höchstens 16 Kandidaten insgesamt, höchstens 4 je Seed.

## Phase 2: Bestätigung (frische Zufallsfolgen, Seed 8086)

Für jeden ausgewählten Kandidaten, sein Eltern-N, sein Eltern-F und die byteweise umgedrehten Fassungen aller drei:

- x + 1: 2048 Leben, Bestehen nach 0 und 256 Versuchen;
- 2x: 4096 Leben, Treffer nach 2560 Versuchen;
- Kopieren: 64 Wechselwirkungen mit zufälligen Partnerbändern (Seed 8086), Programm als aktiver Partner, 8192 Schritte. Gezählt wird der Anteil, in dem der Partner danach eine exakte Kopie trägt, vorwärts oder rückwärts. Dazu kommt der Selbstkopier-Test aus soup2b_lern.py.

Ein Kandidat ist geeignet, wenn alle drei Bedingungen gelten:

1. Bestehen bei x + 1 nach 256 Versuchen mindestens Eltern-N minus 0,05.
2. 2x-Rate höher als beim Eltern-N, wobei die untere Grenze des 95-Prozent-Jeffreys-Intervalls des Verhältnisses über 1 liegt.
3. Exakte Kopien in mindestens 80 Prozent der Wechselwirkungen und höchstens 10 Prozentpunkte unter dem Eltern-N.

Bewertet wird die Ausrichtung wie konstruiert. Die umgedrehte Fassung wird berichtet.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| K1 | Mindestens 25 Prozent der gültigen Kandidaten verlieren in Phase 1 bei x + 1 mehr als 0,05 gegenüber ihrem Eltern-N. | 0,70 |
| K2 | Mindestens ein Kandidat ist in Phase 2 geeignet. | 0,30 |
| K3 | Falls K2 eintritt: Der beste geeignete Kandidat erreicht mindestens die Hälfte der 2x-Rate seines Eltern-F. | 0,40 |
| K4 | Bei mindestens der Hälfte der Kandidaten in Phase 2 ist die 2x-Rate der umgedrehten Fassung kleiner als die Hälfte der Rate wie konstruiert. | 0,50 |

## Formulierung des Ergebnisses

- Positiv: Mit dieser Konstruktionsregel gibt es mindestens einen kopierfähigen Kandidaten mit frühem x + 1-Vorteil und höherer 2x-Lernbarkeit. Ob er in der Suppe bestehen kann, ist eine eigene Frage für einen späteren Einwanderungstest.
- Negativ: Mit der festgelegten Konstruktionsregel und dem festgelegten Suchbudget wurde keine geeignete Kombination gefunden. Das ist kein Nachweis, dass beide Eigenschaften auf 64 Bytes unvereinbar sind.

## Kosten

Phase 1 etwa 131000 Lernleben für 2x und 131000 für x + 1, lokal etwa 30 bis 40 Minuten. Phase 2 höchstens 16 Kandidaten × 6 Fassungen × 4096 Leben, etwa 20 bis 40 Minuten. Es gibt keine Suppenläufe.
