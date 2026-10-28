# stufe3_vererbungstest_ERGEBNIS.md

Geschrieben am 28.10.2026 gegen 13:25 Uhr. Die Vorhersage steht in stufe3_vererbungstest_VORHERSAGE.md, mit Nachtrag 1. Das Werkzeug heißt vererbung.py, der Ablauf stufe3_vererbungstest.py. Gerechnet wurde lokal, etwa 6 s. Rohausgabe in stufe3_beinahe_lauf: vererbungstest_ergebnis.json und vererbungstest_log.txt.

## Teil 1: bekannte Fälle

Das Werkzeug gibt für B, V, N, T4 und G die bekannten Werte für k, k des Produkts, Zyklus und Einstufung wieder. Die Beziehung meldet es als „ganz umgekehrt“: Das Produkt ist das vollständig umgedrehte Genom. Bei allen fünf Genomen sind die Stellen 0 bis 9 das Spiegelbild der Stellen 54 bis 63. Die ganze Umkehr ist deshalb byteweise gleich der früher beschriebenen Umkehr der Stellen 10 bis 53. Das steht in Nachtrag 1, geschrieben vor Teil 2.

In den Berichten zu wettstreit, zyklus, symmetrie und transfer steht noch „Stellen 10 bis 53 umgedreht“. Für die dort untersuchten Genome ist das richtig. Der allgemeinere Befund lautet aber: Die Kopie ist die ganze Umkehr, und der Rahmen dieser Genome ist selbst spiegelbildlich. Die Literatur beschreibt dieses Kopieren in umgekehrter Richtung für BFF bereits (Agüera y Arcas et al. 2024, siehe Literaturnachtrag in stufe3_transfer_ERGEBNIS.md).

Abbildung stufe3_vererbungstest_zyklen.png: Zyklusbilder für die fünf Genome.

## Teil 2

1. Die 27 Einzelschritt-Löser ab N, also `>` an einer der Stellen 14 bis 28 oder `[` an einer der Stellen 30 bis 41, sind alle einseitig. Jeder löst selbst 16 von 16, seine Spiegelform 0 von 16. Mit einer einzigen Ersetzung entsteht ab N (und ebenso ab B) also kein Löser, der die Aufgabe in beiden Formen vererbt. Die Mindestzahl ab B ist damit 2, eine Lösung mit 2 Schritten ist T4. Das gilt für Ersetzungen. Einfügungen und Löschungen kommen in soup3 als Mutation nicht vor und wurden nicht geprüft.
2. Die 120 häufigsten Genome der 12 Beinahe-Arme nach 1024 Epochen: 101 vererben den Nullfall, 14 vererben die volle Lösung (10 in V0_s22, 4 in B0_s23), 0 sind einseitig und 5 fallen unter „sonst“. Diese 5 kommen nur in Armen mit Lernen vor. Es sind kopierende Genome (selfrep1 = 64), die genetisch nur 1 von 16 Eingaben lösen. Zwei davon sind Palindrome, ihr Produkt ist identisch (Zyklus der Länge 1).

| Arm | vererbt voll | vererbt Nullfall | einseitig | sonst |
|---|---|---|---|---|
| B0_s21 | 0 | 10 | 0 | 0 |
| B0_s22 | 0 | 10 | 0 | 0 |
| B0_s23 | 4 | 6 | 0 | 0 |
| B256_s21 | 0 | 9 | 0 | 1 |
| B256_s22 | 0 | 10 | 0 | 0 |
| B256_s23 | 0 | 10 | 0 | 0 |
| V0_s21 | 0 | 10 | 0 | 0 |
| V0_s22 | 10 | 0 | 0 | 0 |
| V0_s23 | 0 | 10 | 0 | 0 |
| V256_s21 | 0 | 8 | 0 | 2 |
| V256_s22 | 0 | 8 | 0 | 2 |
| V256_s23 | 0 | 10 | 0 | 0 |

Alle 236 erzeugten Produkte waren die ganze Umkehr ihres Auslösers, bis auf die 2 identischen Produkte der Palindrome. Bei allen Interaktionen blieb der Auslöser unverändert.

3. Partnerabhängigkeit: Für B, V, N, T4 und G ergab jeder der 96 echten Partner aus den Schnappschüssen dasselbe Produkt wie der Rauschpartner (100 %).

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| W1 | Teil 1 gibt alle 25 Tabellenwerte wieder | 0,85 | in der Sache erfüllt. Die Beziehung wird als „ganz umgekehrt“ beschrieben, das ist bei diesen Genomen gleichwertig (Nachtrag 1) |
| W2 | Keiner der 27 Einzelschritt-Löser ist „vererbt voll“ | 0,60 | erfüllt (alle 27 einseitig) |
| W3 | Alle häufigen Genome mit k = 16 sind „vererbt voll“ | 0,55 | erfüllt (14 von 14) |
| W4 | Mindestens 90 % der häufigen Nullfall-Genome sind „vererbt Nullfall“ | 0,70 | erfüllt (101 von 101) |
| W5 | Mit echten Partnern ist das Produkt in mindestens 95 % gleich | 0,60 | erfüllt (100 %) |
| W6 | Alle Zyklen haben die Länge 2 oder es gibt keinen | 0,75 | nicht erfüllt. 118 Zyklen haben die Länge 2, 2 Palindrome haben die Länge 1. Längere Zyklen kommen nicht vor |

5 von 6 erfüllt, eine davon nur in der Sache. Nach den Wahrscheinlichkeiten erwartet waren etwa 4,1.

## Einordnung

1. In den untersuchten Fällen hält der Test vier Stufen auseinander: Das Genom löst die Aufgabe, es kopiert, seine Spiegelform löst die Aufgabe, und der Zyklus kehrt zurück. Die frühere Erfolgsregel prüfte nur die ersten beiden.
2. Bei den häufigsten Genomen am Ende der Läufe kommt „einseitig“ nicht vor. Einseitige Löser entstehen zwar, zum Beispiel V oder jeder der 27 Einzelschritt-Löser, gehören am Ende aber nicht zu den häufigen. Das passt zum Wettstreit.
3. Die 5 genetisch schwachen Kopierer gibt es nur in Armen mit Lernen. Das passt zur Vermutung, dass Lernen fehlende genetische Leistung verdeckt. Geprüft ist es nicht. Dazu müsste man die Arbeitskopien dieser Genome auswerten.

## Grenzen

Der Test prüft einzelne Interaktionen außerhalb der Suppe. Er zeigt, was ein Genom erzeugt. Wie oft das in der Suppe geschieht, zeigt er nicht. Die Partner kamen aus drei Schnappschüssen. Die Herkunft in der Suppe ist weiterhin nicht protokolliert.
