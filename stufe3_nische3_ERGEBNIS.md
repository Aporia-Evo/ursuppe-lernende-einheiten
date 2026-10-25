# stufe3_nische3_ERGEBNIS.md

Geschrieben 25.10.2026 16:31. Vorhersage: stufe3_nische3_VORHERSAGE.md (25.10.2026 09:25). Nachtrag vor der Nachauswertung: stufe3_nische3_NACHTRAG.md (25.10.2026, etwa 14:05). Gerechnet auf dem Hub von etwa 09:30 bis 16:28 Uhr Ortszeit, 12 Arme. Die Hub-Uhr läuft auf UTC und zeigt eine Stunde weniger. Rohdaten in ursuppe_2b\stufe3_nische3_lauf. Auswertung mit stufe3_nische3_auswertung.py, Nachauswertung mit stufe3_nische3_nach.py.

## Kurzfassung

Nach der wörtlich angewandten Regel lautet die Lesart „Entstehen“. In allen 4 Kandidatenarmen mit Lernen gab es zeitweise genetische 3x-Löser. Die Regel trifft aber nicht, was gemeint war: Es waren nie mehr als 3 gleichzeitig, sie kopieren nicht, und sie entstehen genauso ohne Lernen. Ein verträglicher 3x-Löser ist nicht entstanden.

Die Zuwanderung von 2x-Kopierern in die 3x-Nische ist dagegen stark, mit 4000 bis 6400 Plätzen. In der 2x+1-Nische bestehen mit Lernen am Ende 81 bis 93 Prozent die Prüfung. Das liegt weit über dem, was die Genome allein erklären. Außerdem verliert die 2x-Nische mit Lernen genetisches 2x, während die Phänotypen 2x weiter lösen.

## Prüfungen

- Treiber gegen soup3.py nach 4 Epochen: mit L = 256 und mit L = 0 je 0 abweichende Zeilen.
- Alle 12 Arme vollständig, 1024 Epochen. Die K0-Arme brauchten etwa 5 Minuten, die Arme mit Lernen etwa 3 Stunden.

## Zahlen je Arm

| Arm | G3x max | erstes G3x (Epoche) | G2x in Nische 3 nach 512 | nach 1024 | G2x in Nische 2 nach 1024 | G(2x+1) max | Bestehen Nische 3 Ende | Bestehen Nische 4 Ende |
|---|---|---|---|---|---|---|---|---|
| E256_s11 | 0 | None | 0 | 0 | 0 | 0 | 0.0001 | 0.000 |
| E256_s12 | 0 | None | 0 | 0 | 0 | 0 | 0.0001 | 0.000 |
| E256_s13 | 0 | None | 0 | 0 | 0 | 0 | 0.0000 | 0.000 |
| E256_s14 | 0 | None | 0 | 0 | 0 | 0 | 0.0001 | 0.000 |
| K0_s11 | 2 | 512 | 4346 | 4252 | 15417 | 136 | 0.0000 | 0.259 |
| K0_s12 | 2 | 304 | 4469 | 4003 | 15378 | 109 | 0.0000 | 0.260 |
| K0_s13 | 1 | 224 | 4423 | 4645 | 15458 | 6 | 0.0000 | 0.013 |
| K0_s14 | 2 | 264 | 4312 | 4119 | 15408 | 60 | 0.0000 | 0.201 |
| K256_s11 | 3 | 512 | 5964 | 4736 | 11643 | 129 | 0.0035 | 0.809 |
| K256_s12 | 2 | 304 | 6191 | 3314 | 9048 | 113 | 0.0037 | 0.865 |
| K256_s13 | 2 | 224 | 6367 | 3676 | 9717 | 121 | 0.0040 | 0.884 |
| K256_s14 | 1 | 264 | 6178 | 2126 | 6520 | 99 | 0.0028 | 0.933 |

In den K0-Armen wird die Arbeitskopie nicht mehr aktualisiert. Ihr Zähler phänotypischer Löser ist deshalb dort ohne Bedeutung.

## Vorhersagen

| Nr | Vorhersage | P | Ergebnis |
|---|---|---|---|
| N0 | Gleichheitsprüfungen bestanden | 0,90 | erfüllt |
| N1 | Zuwanderung über 100 in allen K256 | 0,75 | erfüllt, 2126 bis 4736 nach 1024 |
| N2 | Lesart Entstehen oder Übernahme | 0,30 | formal eingetreten (Entstehen), siehe Kurzfassung |
| N3 | Lesart Übernahme | 0,15 | nicht eingetreten |
| N4 | E256 ohne G3x | 0,90 | erfüllt |
| N5 | K0: G3x in höchstens 1 von 4 | 0,85 | verfehlt, 4 von 4 |
| N6 | 2x+1: G_eigen > 0 in mindestens 2 von 4 K256 | 0,30 | erfüllt, 4 von 4, höchstens 99 bis 129 |
| N7 | G2x in Nische 2 nach 1024 über 14000 in allen K256 | 0,85 | verfehlt, 6520 bis 11643 |

Lernen nötig nach der Regel: nein, G3x trat auch in 4 von 4 K0-Armen auf.

## Nachauswertung (post hoc, Nachtrag vor der Rechnung)

Frage 1, verträgliches 3x: In den Messreihen wurden über alle Arme und Messpunkte zusammen 96 Kopiertests an G3x-Genomen gemacht, mit 0 Erfolgen. Viele davon betreffen dieselben Individuen. In den Schnappschüssen fanden sich 4 G3x-Genome. Sie liegen in K0_s11 und K256_s11 an denselben Plätzen, weil beide Arme bis zum Einsetzen denselben Verlauf haben. Alle haben selfrep1 = 0, und alle tragen `}` statt `{` an Stelle 0, etwa `}[.>{å<[->++<]aaaa…`. Für diese 4 Genome bestätigt das die Vermutung: Eine Änderung im Kopiervorspann ergibt 3x und kostet das Kopieren. Vorhersage (kein kopierendes G3x, P 0,75) erfüllt.

Frage 2, Nische 4 (2x+1), nach 1024 Epochen: erwartete Bestehensquote allein aus den Genomen, Σ C(k,3)/C(16,3) gemittelt, gegen die gemessene Quote.

| Arm | erwartet aus Genomen | gemessen | Genome voll 2x+1 |
|---|---|---|---|
| K0_s11 | 0.261 | 0.259 | 87 |
| K0_s12 | 0.261 | 0.260 | 89 |
| K0_s13 | 0.013 | 0.013 | 3 |
| K0_s14 | 0.203 | 0.201 | 56 |
| K256_s11 | 0.526 | 0.809 | 129 |
| K256_s12 | 0.317 | 0.865 | 92 |
| K256_s13 | 0.661 | 0.884 | 97 |
| K256_s14 | 0.205 | 0.933 | 83 |

In den K0-Armen erklären die Genome die gemessene Quote fast genau, die Abweichung liegt höchstens bei 0,003. Die 0,26 kommen also von Genomen, die einen Teil der Eingaben richtig beantworten. Das hatte das Review vermutet. In den K256-Armen liegt die gemessene Quote deutlich darüber, das ist der Beitrag des Lernens. Beide Vorhersagen des Nachtrags sind erfüllt. Auffällig, aber nicht vorhergesagt: Die aus den Genomen erwartete Quote ist mit Lernen in 3 von 4 Seeds höher als ohne, bei Seed 14 gleich (0,205 gegen 0,203). Das könnte auf eine teilweise genetische Annäherung an 2x+1 unter Lernen hindeuten. Bei 4 Seeds ist das nur ein Hinweis. Genom und Arbeitskopie derselben Einheit wurden nicht verglichen.

Frage 3, Nische 2, K256-Arme:

| Arm | G2x genetisch nach 512 | nach 1024 | phänotypisch voll nach 1024 | Bestehen nach 1024 |
|---|---|---|---|---|
| K256_s11 | 15498 | 11643 | 15604 | 0.952 |
| K256_s12 | 15289 | 9048 | 15477 | 0.945 |
| K256_s13 | 15496 | 9717 | 15553 | 0.949 |
| K256_s14 | 15457 | 6520 | 15472 | 0.944 |

Die genetischen 2x-Löser nehmen ab Epoche 640 bis 768 ab. Die phänotypischen Volllöser bleiben bei etwa 15500 und die Bestehensquote bei 0,94 bis 0,95. In den K0-Armen bleibt G2x über 15000. Die Nachfahren verlieren also genetisches 2x und lösen 2x weiter durch Lernen. Vorhersage des Nachtrags (P 0,65) erfüllt.

## Deutung, vorläufig

1. Ein verträgliches genetisches 3x ist in 1024 Epochen nicht entstanden, obwohl zugewanderte 2x-Kopierer die 3x-Nische zu einem Viertel bis einem Drittel füllen und ein kopiererhaltender Weg mit drei Ersetzungen existiert (stufe3_umbau). Die einzigen 3x-Genome sind Kopiervorspann-Varianten, die nicht kopieren.
2. Lernen nutzt die zugewanderte 2x-Struktur für eine verwandte Aufgabe, 2x+1, ohne dass sie erblich wird. Mit Lernen liegt die Bestehensquote dort weit über dem genetischen Anteil. Die genetischen Volllöser bleiben bei etwa 100. Das ist die Möglichkeit, die das Review genannt hatte: Die 2x-Struktur erleichtert das Lernen weiterer Aufgaben. Gezeigt ist es für die Population, nicht für einzelne Einheiten.
3. In der 2x-Nische wirkt Lernen umgekehrt: Wo die Aufgabe durch Lernen gelöst wird, geht die genetische Lösung teilweise verloren. Das passt zum Verdeckungseffekt (hiding effect) in der Literatur zu Plastizität, zum Beispiel Paenke et al. 2007. Die genaue Aussage dort habe ich noch nicht nachgelesen.
4. Die vorab festgelegte Regel war zu schwach formuliert. Künftige Erfolgsregeln für genetische Löser müssen Kopierfähigkeit verlangen.

## Grenzen

Eine Programmform, ein Checkpoint, 4 Seeds aus derselben Ausgangspopulation, 1024 Epochen. Keine Abstammungsverfolgung. Kein Vergleich von Genom und Arbeitskopie derselben Einheit. Die Kopierfähigkeit der etwa 100 genetischen 2x+1-Löser ist nicht geprüft.
