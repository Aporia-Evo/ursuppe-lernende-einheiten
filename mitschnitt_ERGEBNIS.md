# Ergebnis: Diagnoselauf mit Mitschnitt (Herkunft, Lernerfolg, Nachkommen)

Vorhersage: mitschnitt_VORHERSAGE.md, vor dem Gleichheitstest und vor dem Lauf geschrieben. Lauf am 19.10.2026 von 12:53 bis 13:38 Uhr, Epochen 8192 bis 9216, Neustart aus lern256_A_L256 Checkpoint 8192 mit frischen Arbeitskopien. Rohdaten lokal in mitschnitt_A/mitschnitt (1,81 Mio. Geburten, 1385 Lernerfolge, 6,7 Mio. Paare in der 2x-Nische).
Hauptauswertung: Leben ab Epoche 8320 (nach der Einschwingzeit), 1 576 721 Leben, 1182 davon mit voller 2x-Lösung in der Arbeitskopie. Lebensdauer Median 5 Epochen.

## Vorbedingung
M0 (bytegleich mit und ohne Mitschnitt, P 0,90): eingetroffen. Nach 64 Epochen sind Suppe und Logzeilen von Original, Mitschnitt ein und Mitschnitt aus gleich, Mehraufwand etwa 3 %.

## Frage 1: Woher kommen erfolgreiche 2x-Lerner?
Erfolge je Leben nach Klasse des Geburtserbguts:
  Beinahe: 947 von 1 203 716 Leben, 7,9e-4
  Rest: 138 von 163 154, 8,5e-4
  x + 1 voll: 57 von 95 141, 6,0e-4
  x: 40 von 114 710, 3,5e-4
Erfolge je Leben nach Herkunft:
  Kopie aus der 2x-Nische: 932 von 1 158 626, 8,0e-4
  Mutation: 135 von 198 162, 6,8e-4
  Einwanderung aus Nische x oder x + 1: 96 von 166 468, 5,8e-4
  eigene Veränderung (Elternteil = Vorgänger am selben Platz): 7 von 20 947, 3,3e-4
  unbekannt: 12 von 32 518, 3,7e-4
Beinahe-Leben stammen zu 75% aus Kopien innerhalb der 2x-Nische, zu 12% aus Einwanderung und zu 11% aus Mutation. Ihr Elternplatz liegt zu 87,5 % in der 2x-Nische, zu 6,2 % in der x + 1-Nische und zu 5,5 % in der x-Nische.
M1 (mindestens 60 % der Erfolge aus Beinahe-Erbgut, P 0,60): eingetroffen, 80 % (955 von 1192 Erfolgen ab Epoche 8320).
M2 (Beinahe-Elternplatz zu mindestens 80 % in der 2x-Nische, P 0,75): eingetroffen, 87,5 %.
Lesart: Die Beinahe-Lösungen halten sich in der 2x-Nische vor allem durch örtliche Vermehrung. Einwanderung trägt rund ein Achtel bei. Die Vermutung aus lernzeit_ERGEBNIS.md, die Beinahe-Lösungen kämen über Einwanderung aus der verdeckten x + 1-Nische, trifft für diesen Zeitraum nur zu einem kleinen Teil zu. Wie sie sich früher in der Nische durchgesetzt haben, zeigt dieser Lauf nicht.

## Frage 2: Was geschieht nach dem Lernerfolg?
Die Fähigkeit bleibt bis zum Ende des Bandes erhalten, denn die Arbeitskopie wird erst bei einer Geburt ersetzt. Haltedauer nach dem Erfolg: Median 8, Mittel 12 Epochen.
Nachkommen innerhalb derselben Kennung (1270 Kennungen mit mindestens einer Epoche vor und nach dem Erfolg, 12 821 Epochen vorher, 15 272 nachher): 0,101 Nachkommen je Epoche vorher, 0,204 nachher, Verhältnis 2,02 [1,91; 2,14] (Bootstrap über Kennungen).
Zerlegung: Die Ausführungsquote als aktiver Partner steigt von 0,32 auf 1,0. Der Anteil der Ausführungen, die eine Kopie ergeben, sinkt aber von 0,72 auf 0,53, und die Kennung ist je Epoche etwas seltener aktiver Partner (0,44 gegen 0,39). Ein Teil des Rückgangs bei den Kopien könnte daher kommen, dass als Nachkomme nur zählt, wessen Band sich verändert hat. Nachbarn, die schon Kopien sind, zählen also nicht. Das ist nicht geprüft.
M3 (mindestens doppelt so viele Nachkommen je Epoche nach dem Erfolg, P 0,65): knapp eingetroffen, 2,02, untere Intervallgrenze 1,91.
M4 (mittlerer Anteil gelernter 2x-Lösungen 0,05 % bis 0,3 %, P 0,80): eingetroffen, 0,101 %.

## Erben die Nachkommen die Lernbarkeit?
Nachkommen fähiger Eltern (Elternteil hatte bei der Kopie eine gelernte 2x-Lösung): 167 298 Leben, 99 Erfolge, 5,9e-4 je Leben gegen 7,5e-4 für alle Leben. Verhältnis 0,79 [0,64; 0,97] (Jeffreys). Der Unterschied zeigt sich in allen Klassen. Kein Nachkomme trägt 2x im Erbgut.
M5 (Nachkommen fähiger Eltern lernen mindestens 1,5-mal so oft, P 0,40): nicht eingetroffen.
Nachprüfung (post hoc, beschreibend): Je Lernepoche sind es 0,072 gegen 0,081 Erfolge je 1000 Lernepochen, bei etwas kürzeren Leben der Nachkommen (Mittel 8,2 gegen 9,2 Lernepochen). Wenn ein Erfolg mehrere aufeinander aufbauende Änderungen braucht, sind viele kurze Leben nicht gleichwertig mit wenigen langen, und am Laufende abgeschnittene Leben kommen hinzu. Diese Zahlen zeigen deshalb nicht, wie viel die Lebensdauer erklärt.

## Prüfung der Elternzuordnung (post hoc, Nachtrag E1 vor der Rechnung)
Elternteil ist nur der Partner aus einer tatsächlich ausgeführten Interaktion, in der das Band verändert wurde, mit mindestens 56 von 64 gleichen Bytes. Von 1 626 535 ausgeführten Interaktionen mit verändertem b ist das neue b in 96,7 % der Fälle eine exakte Kopie (64 von 64) des alten a. 0,27 % liegen zwischen 40 und 60, 2,9 % unter 40. Die Zuordnung hängt also kaum an der Schwelle. E1 (P 0,70): eingetroffen.
Fast alle Kopien sind rückwärts geschrieben (1 558 265 rückwärts gegen 17 902 vorwärts bei mindestens 56). Ein Nachkomme trägt in der Regel das umgedrehte Programm seines Elternteils. Das ist ein anderes Programm mit möglicherweise anderer Lernbarkeit. Erst in der übernächsten Generation kehrt die Ausrichtung zurück.

## Lesart (Fassung 2, nach Review am 19.10.2026 korrigiert)
Im beobachteten Zeitraum folgt auf einen 2x-Lernerfolg eine höhere gezählte Nachkommenrate. Die zugeordneten Nachkommen zeigen keinen erhöhten beobachteten Lernerfolg. Ob das an ihrem Erbgut, ihren Lerngelegenheiten oder der Zuordnung liegt, ist offen. Die Zuordnung selbst ist nach der Prüfung oben gut gestützt.
Der Vorteil bei den Nachkommen ist teilweise im Modell vorgegeben, denn ein bestandener Test erhöht die Ausführungswahrscheinlichkeit. M3 zeigt, dass er sich auch in gezählten Nachkommen niederschlägt. Offen bleibt, ob dabei Erbgut bevorzugt wird, das unter gleichen Bedingungen zuverlässiger lernt.
M5 misst den beobachteten Lernerfolg unter den jeweiligen Lebensbedingungen, nicht die Lernbarkeit des Erbguts. Lernbarkeit ist eine Erfolgswahrscheinlichkeit. Bei exakt gleichem Erbgut wäre sie unter gleichen Testbedingungen dieselbe. Weil die Nachkommen meist das umgedrehte Programm tragen, ist ein Unterschied in der Lernbarkeit zwischen Eltern und Kindern möglich, aber nicht gezeigt. Ebenso möglich ist, dass der Erfolg der Eltern überwiegend Glück des Lernwegs war. Das ist die zu prüfende Hypothese, nicht das Ergebnis.
Dass kein Erbgut 2x trägt, entscheidet die Baldwin-Frage nicht allein. Hinton und Nowlan (1987) unterscheiden die genetischen Voraussetzungen erfolgreichen Lernens von der Übertragung der konkret gelernten Lösung.
Vorbehalte: ein Lauf, Seed 1, nach Neustart mit frischen Arbeitskopien, Epochen 8320 bis 9216.

## Korrekturhinweis
Fassung 1 schloss, der Vorteil werde kaum vererbt und der Baldwin-Effekt scheitere daran, und sie las die Rate je Lernepoche als Teilerklärung durch die Lebensdauer. Beides tragen die Daten nicht. Fassung 1 bleibt als frühere Artefaktversion erhalten.
