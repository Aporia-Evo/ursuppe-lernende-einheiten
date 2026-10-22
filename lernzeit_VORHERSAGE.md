# Vorhersage: Entwickelt sich bessere Lernbarkeit? (Offline, 4096 Schritte)

Geschrieben: 19.10.2026 10:42, vor der Rechnung. Anlass: grenze_ERGEBNIS.md Fassung 2, Review vom 19.10.2026, Rückfrage beim Nutzer.

## Frage
Lernt Erbgut der 2x-Nische aus späteren Zeitpunkten von Lauf A (mit Lernen) häufiger 2x als frühes Erbgut, und unterscheidet es sich von Lauf B (ohne Lernen)?

## Methode
Bedingungen: Checkpoints 1024, 4096 und 8192 aus lern256_A_L256 und lern256_B_L0, jeweils alle 16384 Bänder der 2x-Nische, je 3 Leben = 49152 Leben je Bedingung.
Frische Arbeitskopie je Leben (Start = Erbgut), Lernregel wie in grenze_VORHERSAGE.md (zufälliges Byte, behalten bei nicht weniger Bits für 2x, Ende bei 128 Bits), Schrittgrenze 4096 beim Lernen und beim Prüfen.
Hauptkennzahl: Anteil der Leben mit voller 2x-Lösung nach 2560 Lernversuchen. Nebenkennzahl: nach 10240.
Seed 777 für alle Bedingungen. Leben mit gleichem Index bekommen damit dieselbe Zufallsfolge (gemeinsame Zufallszahlen), das senkt die Streuung der Vergleiche.
Klasseneinteilung des Erbguts nach den Ausgaben unter 4096 Schritten: "x + 1 ab 1" (Ausgabe x + 1 für alle x von 1 bis 15, volle x + 1-Lösungen eingeschlossen), "x" (Ausgabe x), "Rest".
Vergleich: Verhältnis der Raten mit 95 %-Intervall aus einem Bootstrap über Bänder (2000 Wiederholungen, die 3 Leben eines Bandes bleiben zusammen). "Höher" heißt: Verhältnis mindestens 1,5 und Intervall schließt 1 aus.
Einheit der Aussage: ein Populationslauf je Bedingung. Unterschiede gelten nur für diesen Lauf (Seed 1). Für eine allgemeine Aussage braucht es weitere unabhängige Evolutionsläufe.
Vorwissen: Klassenanteile der 2x-Nische, gemessen mit 512 Schritten (lern256_ERGEBNIS.md): A 1024 54 % x + 1 ab 1, 37 % x; A 8192 82 % und 7 %; B 8192 46 % und 46 %. Verschiedene Erbgutvarianten je Checkpoint: 8700 bis 9150. Rate A 8192 bei S = 2560 mit 4096 Schritten: 1,06e-3 (grenze_ERGEBNIS.md). Das ist dieselbe Bedingung wie hier, mit denselben Seeds, die Zahl ist also schon bekannt und wird hier nur wiederholt.

## Vorhersagen
L1: A 8192 ist höher als A 1024 (Hauptkennzahl). P = 0,35
L2: Innerhalb der Klasse "x + 1 ab 1" ist A 8192 höher als A 1024. P = 0,25
L3: A 8192 ist höher als B 8192. P = 0,70
L4: Innerhalb der Klasse "x + 1 ab 1" ist A 8192 höher als B 8192. P = 0,30
L5: Die Raten in A steigen von 1024 über 4096 bis 8192 (beide Schritte aufwärts, Punktwerte). P = 0,35
L0 (Kontrolle): A 8192 wiederholt die 52 Treffer bei S = 2560 aus grenze_ERGEBNIS.md. P = 0,97

## Lesart
L1 ohne L2: Der Anstieg kommt aus der Zusammensetzung (mehr x + 1-Erbgut), nicht aus Auslese innerhalb einer Klasse.
L2: Hinweis auf Auslese nach Lernbarkeit innerhalb dieses einen Laufs.

## Nachtrag nach der Hauptrechnung, vor einer Zusatzrechnung (19.10.2026 11:31, post hoc)
Die Klasse "x + 1 ab 1" wird geteilt in "x + 1 voll" (auch bei x = 0 richtig) und "Beinahe" (bei x = 0 falsch). Frage: Erklärt diese Unterteilung den Unterschied zwischen A 8192 und B 8192 innerhalb der Klasse?
Z3: Innerhalb der Unterklasse "Beinahe" unterscheiden sich A 8192 und B 8192 nicht nach dem Kriterium oben (Verhältnis mindestens 1,5 und Intervall ohne 1). P = 0,65
Z4: "Beinahe" lernt häufiger 2x als "x + 1 voll" (A und B zusammen, S = 2560, Kriterium oben). P = 0,60

## Zweiter Nachtrag nach Review, vor der Nachauswertung (19.10.2026 12:00, post hoc)
Beide Rechnungen waren nicht vorab festgelegt. Der Punktwert für D1 war vor der Rechnung aus der Tabelle bekannt (1,79 / 1,20 = 1,49).
D1: Verhältnis der Veränderungen (A 8192 / A 1024) / (B 8192 / B 1024) bei S = 2560: Das 95 %-Bootstrap-Intervall schließt 1 ein. P = 0,70
Standardisierung: Raten je Klasse (Beinahe, x + 1 voll, x, Rest), gewichtet mit der gemeinsamen Klassenverteilung aller 6 Bedingungen.
S1: Standardisiert ist A 8192 / A 1024 kleiner als 1,3. P = 0,60
S2: Standardisiert ist A 8192 / B 8192 mindestens 1,5 und das Intervall schließt 1 aus. P = 0,30

## Dritter Nachtrag nach Review, vor der Neuberechnung (19.10.2026 12:38, post hoc)
Der Bootstrap über Bänder hält Klassen mit 0 Treffern in jeder Wiederholung bei 0 und unterschätzt so die Unsicherheit. Neuberechnung der standardisierten Vergleiche: Rate je Bedingung und Klasse aus der Jeffreys-Verteilung Beta(k + 0,5; n - k + 0,5) mit n = Leben, 20000 Ziehungen, gleiche Gewichte wie zuvor. Die 3 Leben eines Bandes werden dabei als unabhängig behandelt, das ist eine Vereinfachung.
J1: Das Intervall für standardisiert A 8192 / A 1024 bei S = 10240 schließt 1 ein. P = 0,55
