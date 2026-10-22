# stufe3_ENTWURF.md

Fassung 3, 21.10.2026. Entwurf zur Besprechung. Das ist keine Vorhersagedatei, gerechnet wird noch nichts.

Korrekturhinweis: Fassung 2 ersetzt Fassung 1 nach einem ersten externen Review, Fassung 3 ergänzt Fassung 2 nach einem zweiten. Die Änderungen stehen in Abschnitt 11 und 12. Frühere Fassungen bleiben als Artefaktversionen erhalten.

## 1. Anlass

Stufe 2b hat gezeigt:

- Lernen im Leben führt in dieser Suppe zur genetischen Übernahme der leichten Aufgabe x + 1.
- Die schwere Aufgabe 2x wird nicht übernommen.
- Selbst konstruierte Programme, die frühe x + 1-Leistung und gute 2x-Lernbarkeit verbinden, setzen sich nicht durch. Sie nutzen ihre Fähigkeit, bekommen dafür aber keinen Auslesevorteil (invasion_ERGEBNIS.md).

Die naheliegende Lesart ist, dass die Suppe den schweren Schritt zu selten belohnt und dass die Leiter keine echten Bausteine enthält, denn x + 1 braucht keine Schleife.

Die Literatur nennt dafür zwei Gegenmittel (Quellen in scope_ml_ki.md):

- Aufgaben, die einen gemeinsamen Baustein teilen (Lenski und andere 2003).
- Ziele, die wechseln und dabei Teilprobleme teilen (Kashtan und Alon 2005; Kashtan, Noor und Alon 2007; Parter, Kashtan und Alon 2008).

Beides garantiert weder die Übernahme eines Bausteins noch bessere Verallgemeinerung. Kouvaris und andere 2017 zeigen auch, dass Anpassung an bekannte Umwelten ohne Sparsamkeitsdruck in unbekannten Umwelten schlechter abschneiden kann.

## 2. Hauptfrage

Lernen Linien, die unter wechselnden Zielen einer Aufgabenfamilie entstanden sind, eine ungesehene Aufgabe derselben Familie bei festem Lernbudget besser als Linien unter festen Zielen? Und ist dieser Vorteil mit Lernen im Leben größer als ohne?

Hauptkennzahl ist der Transfer. Ob er über eine gemeinsame, wiederverwendete Programmstruktur läuft, ist eine zweite Frage. Sie braucht Ausführungsspuren und gezielte Eingriffe und folgt erst, wenn es einen Transferbefund gibt.

## 3. Aufgaben

Alle Schleifenaufgaben haben die Form a · x + b. Multiplikator und Versatz sind die Teilprobleme.

| Rolle | Aufgaben | Stufe im Code |
|---|---|---|
| Einstieg, fest | x, x + 1 | 0, 1 (vorhanden) |
| Training | 2x, 3x, 2x + 1 | 2 vorhanden; 3x und 2x + 1 neu (8, 9) |
| Haupttest, Neukombination | 3x + 1 | 3 (vorhanden) |
| Zusatztests, Übertragung auf neue Werte | 4x + 1, 5x + 3 | 4x + 1 neu (10); 5x + 3 ist Stufe 4 |

3x + 1 verbindet den bekannten Multiplikator 3 (aus 3x) mit dem bekannten Versatz 1 (aus 2x + 1, auch aus der Einstiegsnische x + 1). 4x + 1 und 5x + 3 verlangen neue Werte, sie prüfen also Übertragung über das Gesehene hinaus. Ein Scheitern dort widerlegt eine Fähigkeit zur Neukombination nicht.

Die Einstiegsnischen x und x + 1 bleiben in allen Bedingungen gleich, damit es überhaupt Auslese gibt. In Stufe 2b hat ohne Lernen keine Schleifenaufgabe je bestanden. Aufgaben mit zwei Eingaben wie a + b kommen später, weil sie die Belegung der Ein- und Ausgabezellen ändern.

## 4. Bedingungen (2 × 2)

| | Ziele fest | Ziele wechselnd |
|---|---|---|
| ohne Lernen (L = 0) | B-fest | B-wechsel |
| mit Lernen (L = 256) | A-fest | A-wechsel |

- 5 Nischen zu 128 × 128: x, x + 1 und drei Schleifennischen S1, S2 und S3.
- Fest: S1 hat immer 2x, S2 immer 3x, S3 immer 2x + 1.
- Wechselnd: Die drei Trainingsaufgaben rotieren alle T Epochen um eine Nische weiter. In Phase p hat S_k die Aufgabe Nummer (k + p) mod 3.
- Zu jedem Zeitpunkt ist damit in beiden Bedingungen dieselbe Aufgabenmenge vorhanden, jede Aufgabe in genau einer Nische. Geändert wird nur, welche Nische welche Aufgabe hat. Ein Vorteil von wechselnd kann also nicht aus mehr Aufgabenvielfalt kommen.
- Auch unter festen Zielen sehen Linien durch den seltenen Austausch zwischen Nischen mehrere Aufgaben, räumlich statt zeitlich. Verglichen wird also zeitlicher Wechsel mit räumlicher Verteilung derselben Aufgaben.
- Wechselzeit T: Kandidaten sind 32 und 256 Epochen. Das sind zwei deutlich verschiedene Zeitskalen, keine begründeten Bestwerte. Ein Band lebt typisch 5 bis 10 Epochen. Auch bei T = 32 erlebt daher die Mehrheit der Bänder keinen Wechsel. Untersucht wird also in erster Linie die Anpassung einer Population über Generationen. Ob langlebige Bänder mehrfach umlernen, ist eine zusätzliche Beobachtung. Die Wahl trifft der Vorlauf (Abschnitt 8), nur anhand der Trainingsaufgaben.
- Beim Wechsel bleiben Arbeitskopie, Alter und Erbgut erhalten. Bitzahl und Maske der Arbeitskopie werden unmittelbar nach dem Wechsel für die neue Aufgabe neu berechnet, vor der Abbruchprüfung bei 128 Bits und vor der nächsten Annahmeentscheidung. Das ist nötig: In soup2b_lern.py wird die Bitzahl nur bei Geburt berechnet, und bei 128 Bits bricht die Lernschleife sofort ab. Ohne Neuberechnung würde ein Band, das die alte Aufgabe voll gelöst hat, die neue nie lernen, und genau der untersuchte Effekt wäre künstlich unterdrückt. Die Bestehensmarke wird ohnehin jede Epoche neu aus der Arbeitskopie bestimmt. Einen zweiten Ort, an dem sich die zuständige Aufgabe ändert, gibt es nicht: Bänder wechseln die Nische nicht, und ein Nachkomme in einer anderen Nische wird bei Geburt ohnehin neu bewertet. Dass die Arbeitskopie erhalten bleibt, ist eine Festlegung. So kann Vorwissen aus der alten Aufgabe helfen oder stören.
- Alles andere bleibt wie in Stufe 2b: cnp 0,05, p_succ 1,0, p_base 0,3, Prüfung mit drei verschiedenen Eingaben, Schrittgrenze 4096, Lernregel mit Bits und „nicht schlechter“.
- Gleiche Seeds für alle vier Bedingungen.

## 5. Messgrößen

1. Haupttest, offline: Lernbarkeit von 3x + 1 aus dem Erbgut der drei Schleifennischen bei Epoche 2048 und 4096, mit lernbar.py und angepasstem Ziel. Genotypen aus allen vier Bedingungen bekommen denselben Lerner mit demselben Budget, auch die ohne Lernen entstandenen. So wird die Güte des entstandenen Erbguts gemessen und nicht die Wirkung des Lernens während der Evolution.
2. Zusatztests, offline: dasselbe für 4x + 1 und 5x + 3.
3. Haupttest in der Suppe: Fortsetzung ab Epoche 4096, eine Schleifennische wird auf 3x + 1 umgestellt. Gemessen werden die Epochen, bis die Aufgabe gelöst ist (mindestens 10 Prozent volle Arbeitskopien). Das ist nur in den Bedingungen mit Lernen sinnvoll. Ohne Lernen wird nur genetisches Lösen gezählt.
4. Beschreibend, nicht als Beleg: Anteil der Bänder, deren Erbgut bei x = 15 eine Schleife abhängig von x durchläuft und dabei die Ausgabezelle erhöht. Kopierer haben ohnehin Schleifen, daher gilt diese Zahl nicht als Nachweis eines wiederverwendeten Bausteins.
5. Lernfähigkeit in der Suppe: Bestand gelernter Lösungen je Schleifennische und Erholung nach einem Wechsel.
6. Rechenaufwand: tatsächlich ausgeführte Interpreterschritte, Zahl der Bewertungsaufrufe und CPU-Zeit je Lauf, getrennt für Evolution und Offline-Test. Die Zähler dürfen den Lauf nicht verändern, das prüft der Gleichheitstest.

## 6. Auswertung

- Gepaart je Seed, weil alle vier Bedingungen dieselben Seeds haben.
- Wechseleffekt mit Lernen: A-wechsel minus A-fest. Wechseleffekt ohne Lernen: B-wechsel minus B-fest.
- Wechselwirkung je Seed: d = (A-wechsel minus A-fest) minus (B-wechsel minus B-fest). Die Hypothese „Lernen und Wechsel zusammen“ gilt nur dann als gestützt, wenn d überwiegend positiv ist. Dass A-wechsel den höchsten Mittelwert hat, reicht nicht.
- Test: exakter Vorzeichentest auf d, einseitig, Richtung d > 0, vorher festgelegt. Hauptvergleich ist die Wechselwirkung d, nicht die einzelnen Wechseleffekte. Bei 5 Seeds ist das kleinste erreichbare p einseitig 1/32 = 0,031 (5 von 5), zweiseitig wäre es 2/32 = 0,0625. Das gilt nur für diesen Test. Die Trennschärfe ist gering, ein Nullbefund wäre kein Beleg für fehlenden Effekt. Die Effektgrößen je Seed werden in jedem Fall vollständig berichtet.
- Zwei Budgets getrennt ausweisen: Das Offline-Lernbudget ist für alle gleich. Das Evolutionsbudget ist es nicht, denn Läufe mit Lernen rechnen grob hundertfach mehr. Der Hauptlauf beantwortet nur: Welche Vorgeschichte erzeugt Erbgut, das mit demselben anschließenden Lernbudget besser überträgt? Er beantwortet nicht, welche Methode je verbrauchter Rechenleistung am besten abschneidet. Ein Arm mit gleichem Gesamtaufwand gehört festgelegt nicht in diesen Hauptlauf. Er würde Generationenzahl und Umweltexposition mit verändern und braucht einen eigenen Vergleich.

## 7. Erwartungen aus der Literatur (noch keine Vorhersagen)

- Wechselnde Ziele mit geteilten Teilproblemen erhöhen den Transfer auf 3x + 1 (Kashtan und Alon; Parter und andere).
- Lernen beschleunigt das Entstehen gemeinsamer Teile (Hinton und Nowlan). Bei wechselnden Zielen bleibt Lernfähigkeit eher erhalten (Lande 2009). Aus der Literatur folgt aber keine allgemein richtige Wechselzeit. Es kommt auf Vorhersagbarkeit und auf die Zeit an, bis eine Anpassung sich auszahlt.
- Gegenerwartungen: Wechsel zerstören Fortschritt, bevor er sich festigt. Oder Anpassung an die drei Trainingsaufgaben verschlechtert die ungesehene Aufgabe (Kouvaris und andere).

## 8. Vorarbeiten vor jeder Vorhersagedatei

1. soup3.py als neue Datei, soup2b_lern.py bleibt unverändert. Neu sind die zusätzlichen Stufen, ein Zeitplan, der jeder Nische je Epoche eine Aufgabe zuordnet, und die Neuberechnung von Bitzahl und Maske beim Wechsel.
2. Gleichheitstest: soup3.py mit 3 Nischen, festen Zielen x, x + 1 und 2x und ohne Wechsel muss Byte für Byte denselben Lauf ergeben wie soup2b_lern.py, über 64 Epochen, mit L = 0 und L = 256.
3. Prüftest: Handgeschriebene Lösungen für alle 8 Aufgaben, auch die ungesehenen, müssen 16 von 16 bestehen, mit Schrittzahlen unter 4096. Das ist reine Softwarekontrolle.
4. Wechseltest: Ein Band löst die alte Aufgabe vollständig, bekommt eine neue Aufgabe und muss danach mit korrekt neu bewerteter Arbeitskopie weiterlernen. Alter und Erbgut bleiben dabei unverändert.
5. Vorlauf, offengelegt und nicht gewertet: Seed 1, A-wechsel mit T = 32 und T = 256, dazu A-fest und B-fest, je 1024 Epochen. Er prüft
   - ob die Schleifennischen überhaupt bestehen,
   - ob sich nach einem Wechsel innerhalb der Phase eine messbare Leistungsänderung in der neuen Aufgabe zeigt, etwa ein Wiederanstieg des Bestands gelernter Lösungen,
   - wie teuer die Läufe sind.
   Die ungesehenen Aufgaben, vor allem 3x + 1, werden im Vorlauf nicht gemessen und bleiben bis zur Hauptauswertung unangetastet. Sonst würde aus dem Transfertest nachträglich ein Trainingsziel. Die Entscheidungsregel für T wird vor dem Vorlauf in dessen Vorhersagedatei festgelegt. Sie muss auch den Ausgang „beide Einstellungen liefern zu wenig Signal“ vorsehen, dann wird nicht gewählt, sondern der Entwurf überarbeitet.

## 9. Umfang und Kosten (Schätzung)

- 5 Seeds je Bedingung, als vertretbarer erster Umfang. Endgültig festgelegt wird er erst nach dem Vorlauf.
- A-Läufe: 10 Läufe zu 4096 Epochen. Mit 5 statt 3 Nischen grob 5/3 der Kosten aus Stufe 2b, dort etwa 7 Stunden je Durchgang von 4 Läufen auf dem Hub. Das ergibt etwa 12 Stunden je Durchgang und 3 Durchgänge, also rund anderthalb Tage Hub-Zeit. Der Vorlauf misst das genauer.
- B-Läufe: 10 Läufe, lokal, jeweils Minuten.
- Offline-Test: 20 Läufe × 2 Zeitpunkte × 3 ungesehene Aufgaben. Der Umfang je Teilmessung wird nach dem Vorlauf über die nötige Trennschärfe festgelegt.

## 10. Risiken

- Kein Signal: Die Schleifennischen bestehen auch mit Lernen kaum. In 2b lernten nur etwa 0,1 bis 0,4 Prozent der Bänder 2x. Gegenmittel wären mehr Lernversuche oder ein abgestufter Einstieg. Beides ändert die Frage und müsste vorher festgelegt werden.
- Wechsel zu schnell oder zu langsam: Das zeigt der Vorlauf an den Trainingsaufgaben.
- Rechenaufwand: anderthalb bis zwei Tage auf dem Hub. Der Hub ist geteilt.
- Deutung: Ein Transferbefund sagt noch nichts über den Mechanismus. Ein gemeinsamer Baustein muss später eigens nachgewiesen werden.

## 11. Änderungen gegenüber Fassung 1

1. Feste und wechselnde Bedingung sehen jetzt dieselben Aufgaben. In Fassung 1 sah fest nur zwei der vier Trainingsaufgaben, ein Vorteil von wechselnd hätte also aus größerer Vielfalt kommen können. Dafür gibt es jetzt drei Schleifennischen statt zwei, und die Kosten steigen.
2. Neue Aufteilung: Training 2x, 3x und 2x + 1, Haupttest 3x + 1 als Neukombination, Zusatztests 4x + 1 und 5x + 3 als Übertragung auf neue Werte.
3. Hauptkennzahl ist der Transfer. Die Schleifenkennzahl ist nur noch beschreibend.
4. Auswertung über die Wechselwirkung je Seed, gleicher Lerner offline für alle Genotypen, getrennte Ausweisung der Budgets.
5. Wechselzeit: T = 32 kommt in den Vorlauf, damit auch Wechsel innerhalb eines Lebens geprüft werden. Wahl nur anhand der Trainingsaufgaben.
6. Wechsel im Code präzisiert: Bitzahl und Maske werden neu berechnet, sonst lernt ein voll lösendes Band nie wieder. Die Arbeitskopie bleibt erhalten, als ausdrückliche Festlegung.
7. Neuheit enger gefasst. Shvartzman und Ram 2024 (SeRANN, PLoS Comput Biol, 10.1371/journal.pcbi.1012004) verbinden bereits nicht vererbte, durch Training gefundene Gewichte mit vom Netz selbst erzeugten Genotypkopien. Im Volltext steht ausdrücklich, dass die Gewichte nicht vererbt werden. Pontes, Mobley, Ofria, Adami und Dyer 2020 (Am Nat, 10.1086/706252) untersuchen die Evolution assoziativen Lernens bei digitalen Organismen. Davon habe ich nur Titel und Autoren über Crossref geprüft, nicht den Inhalt. Ein möglicher Eigenbeitrag liegt damit nur im konkreten BFF-Mechanismus und seinem geprüften Transfer, nicht in der Verbindung von Lernen und Selbstkopie an sich.

## 12. Änderungen gegenüber Fassung 2 und festgelegte Entscheidungen

Nach dem zweiten Review sind die offenen Punkte so entschieden:

1. Fünf Nischen und die Aufteilung in Training und Test werden übernommen. Populationsgröße, Nischengröße und Austauschregel sind in allen vier Bedingungen gleich.
2. Der Vorlauf vergleicht T = 32 und T = 256. Die Auswahlregel lässt den Ausgang „zu wenig Signal“ zu.
3. Die Arbeitskopie bleibt beim Wechsel erhalten, mit sofortiger Neuberechnung der Bitzahl wie in Abschnitt 4 beschrieben.
4. Kein Arm mit gleichem Gesamtaufwand im Hauptlauf. Interpreterschritte und CPU-Zeit werden schon jetzt protokolliert.
5. Kosten je Ausführungsschritt kommen später. Sie würden die Suche, die bevorzugten Programme und womöglich gerade die gesuchten Schleifen mit verändern.
6. Statistik präzisiert: exakter Vorzeichentest, einseitig, Richtung und Wechselwirkung als Hauptvergleich vorher festgelegt.

Kleine Präzisierung meinerseits zu Punkt 3: Außer dem Wechsel gibt es keinen Ort, an dem sich die zuständige Aufgabe eines Bandes ändert (siehe Abschnitt 4).

## 13. Nächster Schritt

Vorhersagedatei für die Vorarbeiten aus Abschnitt 8, Punkte 1 bis 4 (soup3.py, Gleichheitstest, handgeschriebene Lösungen, Wechseltest). Danach folgt eine eigene Vorhersagedatei für den Vorlauf mit der Auswahlregel für T. Gestartet wird erst nach dem OK des Nutzers.
