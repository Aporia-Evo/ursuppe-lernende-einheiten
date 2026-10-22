# stufe3_lerner_VORHERSAGE.md

Geschrieben 22.10.2026 08:33, vor jeder Rechnung. Anlass: stufe3_ursache2_ERGEBNIS.md Fassung 2 und ein externer Review dazu. Gerechnet wird eine kleine Prüfung des Lernverfahrens. Eine neue Annahmeregel wird hier nicht festgelegt, sondern nur verglichen.

## Varianten des Lerners

Allen gemeinsam: ein Versuch ist eine zufällige Ersetzung (Stelle und Wert aus demselben Zufallsstrom wie bisher), Schrittgrenze 4096, Bewertung über die Eingaben 0 bis 15, Abbruch bei voller Lösung.

| Kürzel | Bewertung | Annahme |
|---|---|---|
| A | richtige Bits (0 bis 128) | nicht schlechter, also mit neutralen Änderungen (bisherige Regel) |
| B | richtige Bits | nur echte Verbesserung |
| C | Zahl vollständig richtiger Eingaben (0 bis 16) | nicht schlechter |
| D | keine | jeder Vorschlag am unveränderten Startprogramm, angenommen nur eine volle Lösung |

## Übergänge

Jeweils mit 256 Versuchen (Budget der Suppe je Epoche) und mit 1024 Versuchen. Zufallszahlen je Leben gleich über alle Varianten (gemeinsame Zufallszahlen), Seed 9001.

- Ü1 Geburtserbgut zu 2x: alle 16384 Erbgüter der 2x-Nische von AF bei Epoche 768, je 1 Leben.
- Ü2 2x-Lösung zu 3x: die 14 gelernten 2x-Lösungen aus stufe3_ursache2, je 64 Leben.

## Verträglichkeit am unveränderten Programm

Für jede neu gefundene 2x-Lösung aus Ü1 wird am selben Programm geprüft, ohne weiteres Lernen:
- Rechenleistung: 2x auf 16 von 16 Eingaben, das ist durch die Auswahl gegeben;
- Kopierleistung: Selbstkopietest, Schwelle 5, vorwärts und rückwärts getrennt dokumentiert.
Dasselbe für die 3x-Lösungen aus Ü2.

## Auswertung

- Erfolgsanteile je Variante, Übergang und Budget mit Jeffreys-Intervall.
- Paarweise Vergleiche gegen A mit exaktem McNemar-Test über die gepaarten Leben, zweiseitig.
- Kernfrage: Gibt es eine Variante, die bei Ü1 nicht schlechter als A ist und bei Ü2 besser? Nicht schlechter heißt hier: nicht signifikant schlechter (p ≥ 0,05) und Punktschätzer mindestens 0,8 · A.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| W1 | Ü2, 256 Versuche: D liegt zwischen 0,33 und 0,45 (Wiederholung von D1 mit neuem Seed) | 0,90 |
| W2 | Ü2, 256: B erreicht mehr als A | 0,70 |
| W3 | Ü2, 256: C erreicht mehr als A | 0,65 |
| W4 | Ü1, 1024: A zwischen 0,0003 und 0,003 | 0,70 |
| W5 | Ü1, 1024: B erreicht weniger als A, weil neutrale Annahme den Übergang trägt (Stufe 2b) | 0,70 |
| W6 | Ü1, 1024: D erreicht weniger als A | 0,60 |
| W7 | Ü1, 1024: C erreicht höchstens so viel wie A | 0,55 |
| W8 | Kernfrage für mindestens eine der Varianten B oder C mit ja beantwortet | 0,35 |
| W9 | Von den in Ü1 neu gefundenen 2x-Lösungen kopieren unter A weniger als 20 Prozent in mindestens einer Ausrichtung | 0,75 |

Lesart: Eine Regel, die Ü2 erleichtert, aber Ü1 verhindert, hilft der Suppe insgesamt wenig. Erst nach diesem Vergleich werden Annahmeregel, Aufgabenfamilie und Hauptläufe festgelegt.

## Ort und Aufwand

Lokal, 12 Threads, geschätzt 20 bis 40 Minuten. Der Hub wird genutzt, falls er wieder erreichbar ist.

## Bei Fehler

Fehlschläge bleiben erhalten und werden dokumentiert, Parameter werden nicht nachträglich geändert.


## Nachtrag 22.10.2026 09:08, vor dem Hauptlauf

1. Rauchtest: Das Skript stufe3_lerner.py lief mit nur den ersten 128 Leben je Übergang. Diese Leben sind Teil der eigentlichen Daten, gleiche Zufallszahlen. Ich habe ihre Zahlen gesehen:
   - Ü1: alle Varianten 0 Erfolge;
   - Ü2 mit 256 und 1024 Versuchen: A 1 und 1, B 5 und 6, C 1 und 1, D 54 und 101.
   Die Vorhersagen oben bleiben unverändert und werden so gewertet, wie sie geschrieben wurden.
2. Ort: Laut Rauchtest dauert die Rechnung nur wenige Minuten. Sie läuft daher lokal, obwohl der Hub erreichbar ist, denn das Hochladen würde länger dauern als die Rechnung.
