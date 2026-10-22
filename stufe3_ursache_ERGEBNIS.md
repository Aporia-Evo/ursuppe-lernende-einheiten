# stufe3_ursache_ERGEBNIS.md

Korrekturhinweis: Fassung 2 ersetzt den Abschnitt „Deutung“ nach einem externen Review. Fassung 1 hatte drei Aussagen zu weit gefasst: dass 3x vom Erbgut immer zwei Schritte entfernt sei, dass 2x + 1 allgemein mehrere Bytes vor der Schleife brauche, und dass die fehlende genetische Übernahme von 2x das Hindernis sei. Zahlen und Vorhersagen sind unverändert. Fassung 1 bleibt als frühere Artefaktversion erhalten.

Geschrieben 21.10.2026 23:27. Vorhersage: stufe3_ursache_VORHERSAGE.md. Skript: stufe3_ursache.py, lokal, nach dem Freiräumen der Festplatte. Rohdaten liegen in ursuppe_2b\stufe3_ursache (ursache.json, zaehlung.npy, loesungen.npy).

## Ergebnis in einem Satz

Die Vermutung ist widerlegt. Fehlendes Einfügen ist nicht der Engpass. 3x liegt von jeder der 14 gelernten 2x-Lösungen nur eine Ersetzung entfernt. 2x + 1 ist von keiner dieser Lösungen mit einem einzelnen Schritt erreichbar.

## Zahlen

- Gelernte 2x-Lösungen: 14 von 16384 Bändern in 1024 Versuchen, alle 14 verschieden. Alle wurden geprüft.
- Kontrolle mit der Handlösung `><[->++<]`: 0 lösende Ersetzungen für 3x und 2x + 1, 4 Einfügungen für 3x, 1 Einfügung für 2x + 1. Die Nachbarschaftsfunktionen arbeiten also richtig.

| Aufgabe | Schritt | Anteil der Lösungen mit lösendem Nachbarn | mittlere Zahl lösender Nachbarn |
|---|---|---|---|
| 3x | Ersetzung | 1,00 | 34.1 |
| 3x | Einfügung | 0,93 | 35.0 |
| 3x | Löschung | 0,00 | 0.0 |
| 2x + 1 | Ersetzung | 0,00 | 0.0 |
| 2x + 1 | Einfügung | 0,00 | 0.0 |
| 2x + 1 | Löschung | 0,00 | 0.0 |

Beispiele für Gerüste der gelernten Lösungen (nur Befehlszeichen): `[->++{{<]-`, `[.>++<-]`, `[>{++<-]`, `[->++<]`, `[>}}++.}<-]`, `{[>++{<-]]`, `{[>{++<-].`, `{[>++<-.]`

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| U0 | Kontrolle mit Handlösung | 0,95 | erfüllt |
| U1 | mindestens 30 verschiedene Lösungen | 0,80 | verfehlt, 14 |
| U2 | 3x: Einfügen mindestens dreimal so oft wie Ersetzen | 0,60 | verfehlt, Verhältnis 0,93 |
| U3 | 2x + 1: dasselbe | 0,60 | verfehlt, kein einziger lösender Nachbar |
| U4 | Ersetzung erreicht 3x und 2x + 1 jeweils bei unter 20 Prozent | 0,65 | verfehlt, bei 3x 100 Prozent |

## Deutung, vorläufig (Fassung 2)

1. Gezeigt ist nur: Von jeder der 14 gelernten 2x-Lösungen führt eine einzelne Ersetzung zu 3x, im Mittel auf etwa 34 Wegen. Fehlendes Einfügen erklärt die Seltenheit von 3x also nicht.
2. Nicht gezeigt ist, wie weit das Geburtserbgut von 3x entfernt ist. Ebenso offen ist, ob der Lerner einen Weg über eine 2x-Lösung überhaupt geht. Bewertet wird nämlich nach 3x, und Zwischenschritte können dabei schlechter abschneiden und abgelehnt werden.
3. Für 2x + 1 gilt nur: Keine dieser 14 Lösungen hat mit den geprüften Operationen einen direkten Nachbarn, der 2x + 1 löst. Das begründet Zweifel an der jetzigen Aufgabenfamilie. Dass der Versatz allgemein einen bestimmten Baustein mit mehreren Bytes braucht, ist damit nicht gezeigt.
4. Vollständige genetische Übernahme von 2x ist keine Voraussetzung für Fortschritt. Auch vererbte Ausgangspunkte, aus denen 2x schnell gelernt wird, können als Trittstein dienen (Hinton und Nowlan 1987). Offen ist, ob solche Ausgangspunkte entstehen und erhalten bleiben.

## Grenzen

Nur 14 Lösungen, ein Seed, ein Checkpoint (AF, Epoche 768). Geprüft sind nur einzelne Schritte, keine Paare. Über die Suppe selbst sagt das wenig, dort können auch Kopierfehler Bytes verschieben.
