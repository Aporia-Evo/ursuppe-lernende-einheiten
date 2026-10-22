# Vorhersage: Lernbarkeit erfolgreicher Ausgangsprogramme und ihrer Umkehrung (Offline, kein Suppenlauf)

Geschrieben: 19.10.2026 13:59, vor der Rechnung. Anlass: mitschnitt_ERGEBNIS.md Fassung 2, Review vom 19.10.2026.

## Fragen
F-A: Sind die Ausgangsprogramme erfolgreicher Lerner besser lernbar als vergleichbare Programme?
F-B: Verändert das Umdrehen desselben Programms (R(g) = Bytefolge rückwärts) seine Lernbarkeit? Die Kinder tragen fast immer R(g) (mitschnitt_ERGEBNIS.md).

## Auswahl (aus dem Mitschnitt, Leben mit Beginn ab Epoche 8320)
g: 400 zufällig gezogene Leben mit 2x-Lernerfolg (von 1182), ihr Geburtserbgut. Das ist zugleich das Erbgut beim Kopieren, weil jede Veränderung eine neue Kennung erzeugt.
c: 400 Vergleichsleben, zufällig aus allen Leben desselben Zeitraums, geschichtet nach der Klasse des jeweiligen g (gleiche Klassenverteilung), ohne Bedingung auf Erfolg.
R(g), R(c): dieselben Programme mit umgekehrter Bytefolge.
Ziehung mit festem Seed 4711.

## Messung
Je Programm 200 Leben mit frischer Arbeitskopie, Lernregel wie in grenze_VORHERSAGE.md, 2560 Lernversuche, 4096 Ausführungsschritte. Je 80 000 Leben in den Gruppen g, R(g), c und R(c).
Gepaarte Zufallsfolgen: Leben j von Programm i bekommt in g und R(g) denselben Seed, ebenso in c und R(c). Bei den umgedrehten Programmen wirkt ein Vorschlag an Position p auf Position 63 - p, mit gleichem Wert. Seeds sind unabhängig zwischen Programmen und Leben.
Kennzahl: Anteil der Leben mit voller 2x-Lösung je Gruppe. Verhältnisse mit 95 %-Intervall aus einem Bootstrap über Programme, bei dem g und R(g) bzw. c und R(c) als Paar gezogen werden. Für F-A werden g und c unabhängig gezogen.
Softwarekontrolle: 20 Programme aus g mit denselben Seeds erneut gerechnet, Ergebnis muss identisch sein. Ebenso R(R(g)) für dieselben 20 gegen g.
Planungsgröße: Bei einer Rate um 1e-3 sind etwa 80 Treffer je Gruppe zu erwarten. Eine garantierte Genauigkeit ist das nicht.

## Vorhersagen
K0: Die Softwarekontrollen sind identisch. P = 0,98
F1: g ist lernbarer als c (Verhältnis mindestens 1,5 und Intervall ohne 1). P = 0,35
F2: R(g) ist weniger lernbar als g (Verhältnis höchstens 0,67 und Intervall ohne 1). P = 0,35
F3: Bei den Vergleichsprogrammen schließt das Intervall für R(c) / c die 1 ein. P = 0,75
F4: R(g) hat eine niedrigere Punktrate als c. P = 0,45

## Lesart
Ein nicht nachweisbarer Unterschied heißt nicht, dass es keinen gibt, und bei F1 nicht automatisch "überwiegend Glück". Berichtet wird, welche Unterschiede das Intervall noch zulässt.
Trifft F1 und F2 zu, F3 aber auch: Günstige Voraussetzungen werden übertragen, wirken aber in aufeinanderfolgenden Generationen je nach Ausrichtung verschieden.
