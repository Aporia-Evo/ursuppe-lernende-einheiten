# stufe3_vererbungstest_VORHERSAGE.md

Geschrieben am 28.10.2026 gegen 12:34 Uhr, vor jeder Rechnung. Anlass ist das Review vom 28.10. mittags, in dem ein Vererbungstest als erstes Bauziel vorgeschlagen wird. Gerechnet wird erst nach Freigabe durch den Nutzer.

## Ziel

Ich baue einen wiederverwendbaren Test. Er soll beantworten, ob ein Genom seine Aufgabenleistung über die eigene Vermehrung weitergibt. Der Test beobachtet nur und verändert keine Regel der Suppe. Die Spiegelung setzt er nicht voraus, er erkennt sie, und andere Vermehrungsmuster bleiben möglich.

## Werkzeug: vererbung.py

Eingabe sind ein Genom X, die Aufgabenstufe (hier 9, also 2x+1), eine Partnermenge und eine Zahl von Generationen g, voreingestellt 4. Die Ausführung entspricht genau soup3.interact: Das Band X‖P läuft mit evaluate und 8192 Schritten, danach werden beide Hälften zurückgeschrieben.

Für jede Generation und jeden Partner hält der Test fest:
- ob der Auslöser unverändert bleibt,
- das Produkt in der Partnerhälfte,
- k des Produkts auf allen 16 Eingaben und die Liste der falschen Eingaben,
- die Beziehung des Produkts zum Auslöser, ohne Vorannahme bestimmt: identisch; Umkehr eines zusammenhängenden Abschnitts [a, b) bei sonst gleichen Bytes, wobei alle Abschnitte durchsucht und der kleinste passende berichtet wird; ganz umgekehrt; sonst mit Hamming-Abstand,
- ob das Produkt vom Partner abhängt, als Zahl verschiedener Produkte über die Partner.

Über die Generationen: Das Produkt der Generation i wird Auslöser der Generation i+1, mit frischen Partnern. Berichtet werden die Zykluslänge (die erste Generation, in der wieder X entsteht, sonst „kein Zyklus innerhalb g“) und die k-Folge entlang des Zyklus.

Zusammenfassend erhält jedes Genom eine Einstufung:
- „vererbt voll“: alle Formen im Zyklus haben k = 16,
- „einseitig“: X hat k = 16, mindestens eine Form im Zyklus weniger,
- „vererbt Nullfall“: alle Formen k = 15 mit Fehler nur bei x = 0,
- „sonst“.

Partnermengen:
- R: 8 Rauschbänder (Seeds 1 bis 8, wie selfrep1), frische Rauschbänder für spätere Generationen (Seeds 101 bis 108, 201 bis 208, 301 bis 308).
- S: 32 echte Genome, zufällig gezogen (Seed 7) aus n4_1024 von V0_s22, B0_s23 und V256_s21, insgesamt also 96.

## Teil 1: Nachbildung bekannter Fälle (Prüfung des Werkzeugs)

Für B, V, N, T4 und G muss der Test die bekannten Werte mit Partnermenge R wiedergeben:

| Genom | X k | Produkt k | Beziehung | Zyklus | Einstufung |
|---|---|---|---|---|---|
| B | 15 | 15 | Umkehr 10 bis 53 | 2 | vererbt Nullfall |
| V | 16 | 0 | Umkehr 10 bis 53 | 2 | einseitig |
| N | 15 | 15 | Umkehr 10 bis 53 | 2 | vererbt Nullfall |
| T4 | 16 | 16 | Umkehr 10 bis 53 | 2 | vererbt voll |
| G | 16 | 16 | Umkehr 10 bis 53 | 2 | vererbt voll |

Weicht ein Wert ab, ist das Werkzeug fehlerhaft oder die Abschnittssuche liefert einen kleineren Abschnitt mit gleicher Wirkung. Den zweiten Fall berichte ich gesondert. Weitere Läufe gibt es erst nach Klärung.

## Teil 2: Neue Messungen

1. Die 27 Einzelersetzungen von N aus stufe3_wettstreit Teil C, die einen kopierenden vollen Löser ergeben (`>` an 14 bis 28, `[` an 30 bis 41). Das beantwortet die offene Frage aus dem Review zu stufe3_transfer: Gibt es einen vollständigen Einzelschritt-Löser ab N, und damit ab B, der in beiden Formen löst?
2. Die 10 häufigsten Genome jedes der 12 Arme aus stufe3_beinahe nach 1024 Epochen, insgesamt 120. Das ergibt die Einstufung je Arm.
3. Partnerabhängigkeit: B, V, N, T4 und G mit Partnermenge S.

## Vorhersagen

| Nr | Vorhersage | P |
|---|---|---|
| W1 | Teil 1 gibt alle 25 Tabellenwerte wieder | 0,85 |
| W2 | Keiner der 27 Einzelschritt-Löser ist „vererbt voll“ | 0,60 |
| W3 | Unter den 120 häufigsten Genomen sind alle mit k = 16 „vererbt voll“ | 0,55 |
| W4 | Unter den 120 häufigsten Genomen sind mindestens 90 % der Genome mit k = 15 und Fehler nur bei x = 0 „vererbt Nullfall“ | 0,70 |
| W5 | Bei B, V, N, T4 und G ist das Produkt auch mit den 96 echten Partnern in mindestens 95 % der Fälle dasselbe wie mit Rauschpartnern | 0,60 |
| W6 | Alle Zyklen in Teil 1 und Teil 2 haben die Länge 2 oder gar keinen Zyklus. Längere Zyklen kommen nicht vor | 0,75 |

## Darstellung

Für B, V, N, T4 und G zeichne ich je ein kleines Zyklusbild: Genom → Produkt → Rückkehr, mit k und den geänderten Stellen. Eine echte Herkunftsgeschichte in der Suppe ist das nicht. Dafür bräuchte der Treiber ein Herkunftsprotokoll, das zu jedem neu geschriebenen Genom den Auslöser, den Platz und die Epoche festhält. Das wäre ein eigener Schritt mit eigener Vorhersage und Gleichheitsprüfung.

## Grenzen

Der Test prüft einzelne Interaktionen außerhalb der Suppe. „Vererbt voll“ heißt nur, dass die Aufgabenleistung über den gemessenen Zyklus erhalten bleibt. Über den Erfolg in der Population sagt die Einstufung nichts.

## Nachtrag 1 (13:23 Uhr, nach Teil 1 und vor Teil 2 geschrieben)

Teil 1 lieferte für alle fünf Genome die erwarteten Werte für k, k des Produkts, Zyklus und Einstufung. Nur die Beziehung wich ab: Das Werkzeug meldet „ganz umgekehrt“ und nicht „Umkehr 10 bis 53“. Den Grund habe ich geklärt. Bei allen fünf Genomen sind die Stellen 0 bis 9 das Spiegelbild der Stellen 54 bis 63. Deshalb ist die ganze Umkehr byteweise gleich der Umkehr von 10 bis 53. Das Werkzeug prüft „ganz umgekehrt“ zuerst und beschreibt dieselbe Beziehung damit allgemeiner. Das Produkt ist in beiden Beschreibungen dasselbe Genom.

Folge: Die Kopie ist eine vollständige Umkehr des Genoms. Die frühere Beschreibung „Stellen 10 bis 53 umgedreht“ war nicht falsch, sie galt aber nur, weil der Rahmen dieser Genome selbst spiegelbildlich ist.

Für Teil 2 ändere ich das Werkzeug so: Bei „ganz umgekehrt“ meldet es zusätzlich, ob auch eine Umkehr von 10 bis 53 passt. Die Prüfung von Teil 1 gilt als bestanden, wenn die Beziehung „ganz umgekehrt“ ist und zugleich der Umkehr von 10 bis 53 gleicht. W1 werte ich als „in der Sache erfüllt“, mit Verweis auf diesen Nachtrag. Methode und Vorhersagen für Teil 2 bleiben unverändert.
