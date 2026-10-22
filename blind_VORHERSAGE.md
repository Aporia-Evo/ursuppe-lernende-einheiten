# Vorhersage: Lerner gegen blinde Suche (Offline, kein Suppenlauf)

Geschrieben: 19.10.2026 14:29, vor der Rechnung. Anlass: Recherche vom 19.10.2026 und arXiv 2607.01483 (Zufallswege im Programmraum finden Replikatoren mindestens so gut wie Interaktionen).

## Frage
Hilft die Annahmeregel des Lerners ("nicht weniger Bits") gegenüber blinder Suche mit gleichem Budget an Vorschlägen?

## Aufbau
Startprogramme: alle 16384 Bänder der 2x-Nische von lern256_A_L256, Checkpoint 8192, je 3 Leben = 49152 Leben, Seed 777 je Leben wie in grenze_VORHERSAGE.md.
Drei Verfahren, je Leben bis zu 10240 Vorschläge, Zwischenstand bei 2560:
L Lerner: zufälliges Byte an zufälliger Position, behalten bei nicht weniger Bits für 2x. Wie bisher.
W blinder Zufallsweg: dieselben Vorschläge in derselben Zufallsfolge, jede Änderung wird angenommen. Ein Treffer wird protokolliert, sobald ein Kandidat 2x voll löst, dann endet das Leben.
V unabhängige Varianten: Jeder Kandidat ist das Startprogramm mit k zufälligen Ersetzungen (k gleichverteilt 1 bis 4, Positionen und Werte zufällig), ohne Rückkopplung. Treffer wie bei W.
Alle Kandidaten werden auf 16 Eingaben mit 4096 Schritten geprüft. Gezählt werden Vorschläge und ausgeführte Schritte bis zum Treffer oder Budgetende.
Vergleich: Verhältnis der Trefferquoten mit 95 %-Bootstrap über Bänder (die 3 Leben eines Bandes und die drei Verfahren werden gemeinsam gezogen, da gepaart).
Kontrolle: L muss die bekannten 52 Treffer bei 2560 und 173 bei 10240 wiederholen. Gerechnet wird mit der instrumentierten Ausführung, die bandgleich mit dem Original geprüft ist (abgleich_ERGEBNIS.md).

## Vorhersagen
BL0: L wiederholt 52 und 173 Treffer. P = 0,97
BL1: L ist bei 2560 Vorschlägen besser als W (Verhältnis mindestens 1,5, Intervall ohne 1). P = 0,80
BL2: L ist bei 2560 Vorschlägen besser als V (dasselbe Kriterium). P = 0,60
BL3: L ist auch je ausgeführtem Schritt besser als W und als V (Treffer je 1e9 Schritte, Punktwerte). P = 0,70

## Lesart
Ist L nicht besser als W oder V, trägt die Annahmeregel nichts bei, und der Weg über das Tal käme von der Zahl der Versuche. Ein nicht nachweisbarer Unterschied heißt nicht, dass es keinen gibt. Berichtet wird, was das Intervall zulässt.
