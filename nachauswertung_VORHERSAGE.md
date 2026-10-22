# Vorhersage: Nachauswertungen aus vorhandenen Daten (Kopierketten, Zerlegung, Nachkommen nach Alter)

Geschrieben: 19.10.2026 14:27, vor der Rechnung. Anlass: Recherche vom 19.10.2026, vom Nutzer freigegeben. Alles post hoc zu den jeweiligen Läufen.

## N-A Kopierketten über zwei Schritte (Mitschnitt, Leben ab Epoche 8320)
Kind = Geburt in der 2x-Nische, deren Elternteil (nach der bisherigen Zuordnung) ein anderes Band der 2x-Nische ist, mit exakter Kopie (64 von 64 vorwärts oder rückwärts). Enkel = ebenso ein Kind dieses Kindes. Verglichen wird das Geburtserbgut.
N1: Mindestens 90 % der Kinder sind byteweise das umgedrehte Erbgut des Elternteils. P = 0,85
N2: Mindestens 90 % der Enkel sind byteweise gleich dem Erbgut des Großelternteils. P = 0,80

## N-B Zerlegung der mittleren Lernbarkeit (lernzeit-Daten, A 1024 gegen A 8192)
Mittlere Rate p = Summe über Klassen f_c * p_c (Klassen Beinahe, x + 1 voll, x, Rest; 2x kommt im Erbgut nicht vor).
Änderung = Teil Zusammensetzung (Summe (f8 - f1) * mittleres p_c) + Teil innerhalb der Klassen (Summe mittleres f_c * (p8 - p1)). Intervalle aus Jeffreys-Ziehungen je Klasse wie in lernzeit_ERGEBNIS.md Fassung 3.
N3: Bei S = 2560 ist der Teil Zusammensetzung größer als der Teil innerhalb der Klassen (Punktwerte). P = 0,60

## N-C Nachkommen nach Alter abgeglichen (Mitschnitt)
Band-Epochen der Leben ab 8320 nach Alter (Epochen seit Geburt) und Zustand (fähig ab dem Erfolg, sonst nicht fähig). Nachkommen wie in mitschnitt_VORHERSAGE.md. Verhältnis der Nachkommenraten fähig gegen nicht fähig nach Mantel-Haenszel über die Altersschichten.
N4: Das altersabgeglichene Verhältnis ist mindestens 1,5. P = 0,70

## Nachtrag nach Review, vor der Neuberechnung des Intervalls (19.10.2026 15:16, post hoc)
Das Intervall für N4 wird neu aus einem Cluster-Bootstrap berechnet. Die Leben werden zufällig auf 2000 Gruppen verteilt, und die Gruppen werden gezogen (2000 Wiederholungen). So bleiben alle Beobachtungen einer Kennung zusammen. Keine neue Vorhersage, nur die Unsicherheitsangabe ändert sich.
