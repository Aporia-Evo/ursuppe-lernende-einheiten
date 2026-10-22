# Was dem Modell fehlt (Notiz, 19.10.2026)

Diskussionsstand nach den Läufen vom 18. und 19.10.2026, ohne neue Rechnung. Ausgewählt sind drei Punkte, die zu den beiden offenen Befunden passen: Ohne Lernen geht nichts über x + 1 hinaus, und mit Lernen kommt nichts im Erbgut an.

## 1. Mutation nur durch Ersetzen
Die Suppe mutiert durch Ersetzen einzelner Bytes. Einfügen, Löschen und Verdoppeln gibt es nicht. Von [->+<] zu [->++<] sind es drei Ersetzungen, aber nur eine Einfügung. Ein Teil der gemessenen Talbreite (mindestens 4 Ersetzungen, tal_ERGEBNIS.md) könnte deshalb von der Mutationsart kommen und nicht von der Aufgabe. Nicht geprüft. Prüfbar wäre es mit einem Nachbarschaftsscan, der Einfügen und Löschen zulässt.

## 2. Zwischenstufen sind keine Bausteine
Lenski, Ofria, Pennock und Adami (2003, Nature 423: 139 bis 144, DOI 10.1038/nature01568) fanden in Avida die komplexe Funktion EQU nur, wenn einfachere Teilfunktionen belohnt wurden. Ohne solchen Lohn entstand sie in keiner Population. Unsere Stufen x und x + 1 sind keine Bausteine von 2x, sie liegen daneben. Der Trittstein "x verschieben" scheiterte, weil mit nur einer Eingabe jede Aufgabe mit Steigung 1 ohne Schleife lösbar ist (trittstein_ERGEBNIS.md).
Idee, nicht geprüft: Mit zwei Eingaben a und b ist a + b ohne Schleife nicht lösbar, weil b keine Konstante ist. Zugleich ist a + b ein Baustein für 2a. Eine Leiter mit zwei Eingaben könnte so echte Zwischenstufen liefern.

## 4. Lernen kostet nichts
Mayley (1996, Evolutionary Computation 4(3): 213 bis 234, DOI 10.1162/evco.1996.4.3.213) beschreibt, dass erst der Abgleich von Kosten und Nutzen des Lernens den Druck erzeugt, Gelerntes ins Erbgut zu übernehmen. Dazu kommt eine Bedingung an die Räume: Was im Raum des Gelernten nahe liegt, muss auch im Erbgut nahe liegen (neighborhood correlation). Bei uns kostet Lernen nichts, und der Lerner überschreibt oft große Teile des Bandes, die Nähe ist also nur teilweise gegeben. Das starke Verdecken (lern256_ERGEBNIS.md) ist damit zu erwarten.
Eine aktuelle Arbeit (arXiv 2610.09347, Oktober 2026) berichtet über viele Problem- und Lerner-Kombinationen, dass Lernerkapazität und Assimilation einander entgegenstehen. Ein stärkerer Lerner würde danach das Assimilationsproblem eher verschärfen. Nur über eine Suche gesehen, nicht gelesen.

## Ergänzungen aus dem Review (19.10.2026)
Offene mechanistische Frage: Verschafft eine gelernte 2x-Lösung ihrem Träger tatsächlich mehr erfolgreiche Nachkommen? Ohne diesen Zusammenhang können Arbeitskopien besser werden, ohne dass die Selektion besser lernbares Erbgut begünstigt. Prüfpunkt nach dem Abgleich der Prüfprogramme.
Zur Schwachstelle "L = 256 nach dem Offline-Test gewählt": Die Wahl anhand eines Vorversuchs ist legitim. Der Lauf mit vorab festgelegter Auswertung und neuen Daten bleibt aussagekräftig. Der Vorversuch selbst zählt aber nicht als unabhängige Bestätigung.
