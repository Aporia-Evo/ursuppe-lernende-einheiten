# stufe3_spur2_VORHERSAGE.md

Geschrieben 23.10.2026 08:03, vor jeder Rechnung. Anlass: Review vom 23.10. zu stufe3_spur_ERGEBNIS.md.

## Korrektur zu meinem letzten Bericht

1. Ich hatte geschrieben, die Daten für die Nachauswertung lägen in spur.npz. Das stimmt nicht. snapf und snapo enthalten nur Fortschritt und Abweichung als Zahlen, nicht die Programme. Die Spur muss deshalb noch einmal gerechnet werden, mit denselben Seeds und demselben Code, und diesmal mit gespeicherten Programmen.
2. Meine vorgeschlagene Lesart (Abstand bleibt bei 7, also Suche ohne Richtung; Abstand sinkt, also Problem der Vorschlagsverteilung) ziehe ich zurück. Das Review hat recht: Auch bei gleichem Mindestabstand können sich die Zahl erreichbarer Ziele, die hilfreichen Mutationen und die Bewertung ändern.
3. Auch der Satz, die Abweichung betreffe „fast alle Stellen“, war zu stark. In soup3 sind 10 Bytewerte Befehle, dazu kommt NUL. Die übrigen 245 Werte sind als Befehl wirkungsgleich. Als Daten unterscheiden sie sich aber, etwa wenn ein Kopf auf das Programm zeigt. 49 veränderte Bytes belegen deshalb zunächst nur genetische Drift.

## Nachtrag vor der Rechnung, Überschlag aus vorhandenen Zahlen, post hoc

Ein Vorschlag trifft eine bestimmte Stelle mit einem bestimmten Wert mit der Wahrscheinlichkeit 1/64 · 1/256 = 1/16384. Bei rund 7 offenen Wegstellen und 16384 Versuchen sind also etwa 7 Treffer auf Wegstellen je Leben zu erwarten. Trotzdem blieben 1294 von 2016 Leben bei Fortschritt 0. Wenn der Überschlag stimmt, entstehen die Wegschritte also durchaus, werden aber meist abgelehnt, weil die Bits sinken oder das Kopieren nicht mehr klappt. Das widerspricht meiner Formulierung „betritt den Weg fast nie“ nicht, verschiebt aber die Ursache von der Seltenheit der Vorschläge zur Ablehnung. Teil A misst das direkt.

## Methode

Teil A, Wiederholung der Spur: stufe3_spur.py unverändert (Regel A, Kopierschutz selfrep1 ≥ 5, 504 Genotypen × 4 Leben, Seed 9201, 16384 Versuche), mit zusätzlichen Zählern, die den Zufallsstrom nicht berühren:
- Programm und Bitwert ps an den 16 Schnappschüssen alle 1024 Versuche und am Ende, also 17 Zustände je Leben.
- Wegvorschläge: Vorschläge, die eine noch offene Wegstelle auf ihren Zielwert setzen. Gezählt werden alle, die wegen sinkender Bits abgelehnten und die wegen des Kopierschutzes abgelehnten.

Teil B, Ziele an jedem Zustand: dieselbe Suche wie in stufe3_distanz, also dieselben 50 Bauformen aus formen.json, jede Position, Ziel 2x auf allen 16 Eingaben (full16, Stufe 2) und selfrep1 ≥ 5. Je Zustand werden festgehalten:
- neuer Mindestabstand D(t), als obere Schranke der wahren Mindestdistanz,
- Bauform und Position des nächsten Ziels,
- Abstand und Gültigkeit der ursprünglichen Bauform an der ursprünglichen Position, angewandt auf das aktuelle Programm, h_orig(t),
- Zahl gültiger Konstruktionen nval und Zahl verschiedener gültiger Zielprogramme (über Hashwerte),
- Zahl der Ziele im Mindestabstand.

Teil C, Funktion an jedem Zustand: Ausgaben auf den 16 Eingaben, Bitwert, selfrep1 sowie Befehlsklassen-Drift. Diese zählt die Stellen außerhalb des Weges, deren Klasse (10 Befehle, NUL, Rest) sich gegenüber dem Start geändert hat.

Auswertung je Leben, nicht nur über Mittelwerte. Gezählt wird, wie viele Leben einem neu bestimmten Ziel näherkommen und wie viele aufeinanderfolgende Schnappschüsse die Annäherung hält. Alle Aussagen gelten nur für die gespeicherten Zeitpunkte. Kurze Annäherungen zwischen zwei Schnappschüssen bleiben unsichtbar.

Ort: Hub, falls erreichbar, sonst lokal mit Nachtrag. Dauer geschätzt 44 Minuten für Teil A und 60 bis 120 Minuten für Teil B.

## Entscheidungsregel

Die Frage aus dem Review lautet: Nähert sich der Lerner anderen Zielen dieser Bauformenfamilie, obwohl er dem ursprünglichen fernbleibt?

Annäherung an ein anderes Ziel liegt in einem Leben vor, wenn es einen Schnappschuss t ≥ 1 gibt mit D(t) ≤ D(0) − 2 und D(t) < h_orig(t).
- Mindestens 5 Prozent der Leben: ja.
- Unter 1 Prozent: nein.
- Dazwischen: selten.
Als Nebenzahl wird die Schwelle D(0) − 1 berichtet.

Auch ein Ja erklärt die erfolglose Suche nicht abschließend.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| Q0 | Teil A gibt alle Felder aus spur.npz identisch wieder | 0,95 |
| Q1 | Median der Wegvorschläge je Leben liegt zwischen 4 und 10 | 0,75 |
| Q2 | Mindestens 80 Prozent der Wegvorschläge werden abgelehnt | 0,70 |
| Q3 | Unter den Ablehnungen von Wegvorschlägen überwiegt sinkender Bitwert gegenüber dem Kopierschutz | 0,60 |
| Q4 | Lesart der Entscheidungsregel: nein oder selten | 0,75 |
| Q5 | Median über Leben von min_t D(t) − D(0) ist 0 | 0,60 |
| Q6 | Median von D(Ende) − D(0) ist mindestens 0 | 0,75 |
| Q7 | Zielwechsel am Ende, also h_orig > D oder ursprüngliche Konstruktion ungültig, in mindestens 30 Prozent der Leben | 0,50 |
| Q8 | Median des Verhältnisses nval(Ende)/nval(0) liegt zwischen 0,5 und 1,5 | 0,60 |
| Q9 | Median der Befehlsklassen-Drift am Ende höchstens 5 | 0,65 |
| Q10 | In mindestens 50 Prozent der Leben weicht der Ausgabevektor am Ende vom Start ab | 0,55 |
| Q11 | selfrep1 ≥ 5 in allen Zuständen, als Prüfung des Kopierschutzes | 0,95 |

## Grenzen

Ein Seed, ein Checkpoint, nur die 50 Bauformen. D(t) ist eine obere Schranke. Es gibt nur 17 Zeitpunkte je Leben.
