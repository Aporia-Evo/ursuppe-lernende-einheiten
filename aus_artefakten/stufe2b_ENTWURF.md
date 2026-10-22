# Stufe 2b: Entwurf, Fassung 2 (Stand 18.10.2026, 12:27 Uhr). Fassung 1 vom 18.10.2026, 11:07 Uhr, Europe/Berlin)

## Frage

Kommen lernfähige Replikatoren in einer Suppe mit Nischen weiter die Aufgabenleiter hinauf als nicht lernende? Die Nischen bleiben in beiden Bedingungen gleich. Das Z80-Paper (2607.09211) zeigt, dass Nischen mit seltenem Austausch die Decke schon ohne Lernen durchbrechen. 2b fragt, ob Lernen im Leben darüber hinaus etwas bringt.

## Aufbau

Grundlage ist cubff bei Commit f212e84, Sprache bff_noheads, erweitert um Schalter, die standardmäßig aus sind.

Suppe:
- 2^17 Bänder zu 64 Byte, aufgeteilt in 8 Nischen zu je 128 mal 128 Zellen (Torus innerhalb der Nische).
- Mutationsrate und Schritte pro Interaktion wie in cubff (0,024 % pro Byte und Epoche, 8192 Schritte).
- Start in allen Nischen gleich: die Hälfte der Bänder ist der Palindrom-Kopierer aus 2a mit neutralen Füllbytes, die andere Hälfte ist zufällig. So hatte es der Nutzer für 2a entschieden. Der spontane Ursprung ist nicht Gegenstand von 2b.

Paarung:
- Jede Epoche bekommt jedes Band einen Partner, zu 95 % einen zufälligen direkten Nachbarn (von Neumann) in der eigenen Nische, zu 5 % ein beliebiges Band aus der ganzen Suppe (Cross-Niche Pollination wie im Z80-Paper).
- Überschneidungen werden aufgelöst, sodass jedes Band in höchstens einem Paar steckt.
- Das erste Band (P1) läuft als Initiator mit Wahrscheinlichkeit 1,0, wenn es den Test bestanden hat, sonst 0,3. Der Ablauf ist wie in cubff: P1 und P2 werden aneinandergehängt, die Ausführung startet bei P1.

Test (Kompetenz):
- Speicher = Ein/Ausgabe-Band (64 Byte) gefolgt vom Programm (64 Byte). Byte 0 enthält x, alle anderen sind 0. Die Köpfe starten bei Byte 0, also auf x. Der Programmzähler startet ebenfalls bei 0 und läuft über das Ein/Ausgabe-Band, dessen Werte 0 bis 15 keine Befehle sind, ins Programm.
- Ausgabe ist Byte 1, verglichen wird mit f(x) mod 256.
- Bestanden heißt: richtig für 3 zufällige x aus 0 bis 15 ohne Zurücklegen.
- Schrittgrenze vorläufig 4096. Begründung: Handgeschriebene Lösungen brauchen für lineare Aufgaben höchstens 226 Schritte, für x² bei x = 15 aber 3180 (Programm mit 29 Byte). Mit 512 Schritten wie im Z80-Paper wäre x² in BFF nicht lösbar. Der Pilot misst die Kosten.
- Der Test schreibt nichts in das vererbte Band zurück.

Aufgabenleiter, eine Stufe pro Nische (vorläufig, der Pilot kann anpassen):
1. x
2. x + 1
3. 2x
4. 3x + 1
5. 5x + 3
6. x²
7. x² + x
8. 2x² + 1

Prüfung der Machbarkeit vorab mit dem Interpreter aus soup.c in Python: Handgeschriebene Programme lösen x (2 Byte), x + 1 (4 Byte), 2x (7 Byte), 3x + 1 (11 Byte) und x² (29 Byte) auf allen 16 Eingaben. Zusammen mit dem 12 Byte langen Kopierer passt x² in ein Band.

Lerner (Lebenszeit-Suche im eigenen Code, Entscheidung des Nutzers):
- Jedes Band hat eine Arbeitskopie (Phänotyp). Bei der Geburt ist sie gleich dem Band.
- Geburt heißt, dass sich irgendein Byte des Bandes gegenüber der letzten Epoche geändert hat, durch Mutation, durch Überschreiben oder durch eigene Ausführung.
- Pro Epoche, solange die Kopie nicht alle 16 Eingaben löst: bis zu L Versuche. Ein Versuch ersetzt ein zufälliges Byte der Kopie durch einen zufälligen Wert und zählt die richtigen Bits der Ausgabe über alle 16 Eingaben (0 bis 128). Die Änderung bleibt, wenn diese Zahl nicht sinkt. Gelöst heißt weiterhin 128 von 128, also alle 16 Eingaben exakt richtig.
- Der Test für die Interaktionswahrscheinlichkeit läuft auf der Kopie. In Interaktionen und beim Kopieren zählt nur das Band. Gelerntes wird nie zurückgeschrieben, also nicht vererbt.
- Bei L = 0 ist die Kopie immer gleich dem Band. Das ist die Kontrolle.

## Messgrößen

Alle 256 Epochen pro Nische:
- Anteil bestanden (Test mit 3 Eingaben)
- Anteil voll richtig (16 von 16), getrennt für Band und Kopie
- Geburten
- bei L > 0 die mittlere Zahl angenommener Änderungen

Alle 1024 Epochen der Anteil an Selbstkopierern laut cubff-Detektor (offener Punkt 3 des Handovers).

Gelöst heißt: mindestens 10 % der Nische sind voll richtig, an zwei aufeinanderfolgenden Messpunkten.

Hauptgröße: die schwerste gelöste Stufe je Lauf, bewertet an der Kopie (was die Population kann), und die Epoche, in der sie gelöst wurde. Nebengröße: dasselbe bewertet am Band (angeboren).

## Abweichungen vom Z80-Paper

- BFF statt Z80, 64 statt 32 Byte, 8 statt 32 Nischen, 2^17 statt 2^19 Programme.
- 4096 statt 512 Schritte im Test, weil BFF keine Rechenbefehle hat.
- Kein Zurückschreiben nach dem Test, damit die Lernbedingung nicht lamarckistisch wird. Das gilt gleich in beiden Bedingungen.
- Start mit Kopierer statt rein zufällig.
- Viel weniger Epochen: Das Z80-Paper lief 1 Million Epochen, hier legt der Pilot fest, was in Colab geht.

## Grenzen vorab

- Lernen kostet Rechenzeit, die die Kontrolle nicht bekommt. Ein Vorteil des Lernens kann also auch einfach aus mehr Suche entstehen. Eine Kontrolle mit gleichem Budget ist nicht eingeplant und wäre ein eigener Schritt.
- Das Lernen ist von außen eingebaut, nicht selbst entstanden.
- Die Leiter ist von Hand gewählt.

## Ablauf

Patch in cubff, Tests in Colab (Regression: alle Schalter aus, Seed 2 muss den Übergang bei Epoche 11585 zeigen), Pilot (zählt nicht), Hauptvorhersage, Hauptläufe, Auswertung.

## Änderungen in Fassung 2 (18.10.2026, 12:27 Uhr)

- Lernregel: richtige Bits statt richtiger Eingaben, behalten wenn nicht schlechter. Grund: In Test 3 (Colab) lernte die alte Regel bei L = 64 in 3072 Epochen nur die Stufen x und x + 1, obwohl nur ein Byte fehlte. Ein Nachbau in numba zeigte dasselbe und verglich fünf Regeln (lerner_regeltest.md). Die neue Regel löste dort 24 von 32 Fällen, die alte 9 von 32. Entscheidung des Nutzers. Die Änderung erfolgte vor jedem Pilotlauf.
- Testergebnisse in Colab: Der Patch rechnet mit allen Schaltern aus wie das Original (512 Epochen Byte für Byte, Seed 2 mit Übergang bei 11585 wie auf der CPU). Der Aufgabentest bewertet die Lösungen aller 8 Stufen richtig. Paarung über Nischengrenzen 3,95 %. Eine Epoche in voller Größe mit L = 0 dauert 0,108 s auf der T4.
