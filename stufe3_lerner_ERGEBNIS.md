# stufe3_lerner_ERGEBNIS.md

Geschrieben 22.10.2026 09:11. Vorhersage: stufe3_lerner_VORHERSAGE.md mit Nachtrag. Der Nachtrag legt offen, dass ein Rauchtest die ersten 128 Leben je Übergang schon gezeigt hatte. Gerechnet lokal in 73 Sekunden. Rohdaten in ursuppe_2b\stufe3_lerner_lokal\lerner_out.

## Ergebnis in drei Sätzen

Keine der verglichenen Regeln ist bei beiden Übergängen besser als die bisherige Regel A. Neutrale Annahme hilft beim ersten Schritt zu 2x und schadet beim zweiten Schritt zu 3x. Keine der 27 neu aus Geburtserbgut gelernten 2x-Lösungen (13 unter A, 8 unter B, 6 unter C) kann sich im Selbstkopietest kopieren.

## Erfolge

Kürzel: A richtige Bits und nicht schlechter (bisher), B richtige Bits und nur Verbesserung, C Zahl richtiger Eingaben und nicht schlechter, D Vorschläge stets am unveränderten Startprogramm.

In Klammern stehen Anteil und Jeffreys-Intervall (95 Prozent). Dahinter folgt der exakte McNemar-Test gegen A, zweiseitig, über die gepaarten Leben.

| Übergang | Versuche | Regel | Erfolge |
|---|---|---|---|
| Ü1 | 256 | A | 3 von 16384 (0,0002, 0,0001 bis 0,0005) |
| Ü1 | 256 | B | 2 von 16384 (0,0001, 0,0000 bis 0,0004); nur B 2, nur A 3, p = 1,0000 |
| Ü1 | 256 | C | 1 von 16384 (0,0001, 0,0000 bis 0,0003); nur C 0, nur A 2, p = 0,5000 |
| Ü1 | 256 | D | 0 von 16384 (0,0000, 0,0000 bis 0,0002); nur D 0, nur A 3, p = 0,2500 |
| Ü1 | 1024 | A | 13 von 16384 (0,0008, 0,0004 bis 0,0013) |
| Ü1 | 1024 | B | 8 von 16384 (0,0005, 0,0002 bis 0,0009); nur B 8, nur A 13, p = 0,3833 |
| Ü1 | 1024 | C | 6 von 16384 (0,0004, 0,0002 bis 0,0008); nur C 3, nur A 10, p = 0,0923 |
| Ü1 | 1024 | D | 0 von 16384 (0,0000, 0,0000 bis 0,0002); nur D 0, nur A 13, p = 0,0002 |
| Ü2 | 256 | A | 15 von 896 (0,0167, 0,0098 bis 0,0268) |
| Ü2 | 256 | B | 31 von 896 (0,0346, 0,0241 bis 0,0481); nur B 16, nur A 0, p = 0,0000 |
| Ü2 | 256 | C | 14 von 896 (0,0156, 0,0090 bis 0,0254); nur C 1, nur A 2, p = 1,0000 |
| Ü2 | 256 | D | 361 von 896 (0,4029, 0,3711 bis 0,4353); nur D 346, nur A 0, p = 0,0000 |
| Ü2 | 1024 | A | 15 von 896 (0,0167, 0,0098 bis 0,0268) |
| Ü2 | 1024 | B | 68 von 896 (0,0759, 0,0599 bis 0,0946); nur B 53, nur A 0, p = 0,0000 |
| Ü2 | 1024 | C | 14 von 896 (0,0156, 0,0090 bis 0,0254); nur C 1, nur A 2, p = 1,0000 |
| Ü2 | 1024 | D | 753 von 896 (0,8404, 0,8153 bis 0,8633); nur D 738, nur A 0, p = 0,0000 |

Ü1: Geburtserbgut zu 2x, 16384 Erbgüter der 2x-Nische von AF bei Epoche 768, je 1 Leben. Ü2: 14 gelernte 2x-Lösungen zu 3x, je 64 Leben.

Bei A fallen alle 15 Erfolge in Ü2 in die ersten 256 Versuche, danach kommt keiner mehr dazu.

## Kopiertest der gefundenen Lösungen

Selbstkopietest, Schwelle 5, am unveränderten Endprogramm:

| Regel und Übergang | Lösungen | kopieren vorwärts | kopieren rückwärts |
|---|---|---|---|
| Ü1_A | 13 | 0 | 0 |
| Ü1_B | 8 | 0 | 0 |
| Ü1_C | 6 | 0 | 0 |
| Ü1_D | 0 | 0 | 0 |
| Ü2_A | 15 | 0 | 0 |
| Ü2_B | 68 | 0 | 0 |
| Ü2_C | 14 | 0 | 0 |
| Ü2_D | 753 | 0 | 0 |

Die 2x-Lösungen aus Ü1 unter A haben die Gerüste `[>{++<-]`, `[>{++<-]`, `[.>++<-]`, `[>{++<-].`, `[>{.++{<-]`, `[}>++<-]`, `{[>.++<-]{[{`, `[->{++<]{>.{`, `[.>++<-]`, `{[>++{<-{]`, `[.>{++<-]`, `[>++<-{][`, `[->+{+<]`. Das sind Rechenschleifen ohne Kopierteil.

## Vorhersagen

| Nr | P | Ergebnis |
|---|---|---|
| W1 Ü2, 256: D zwischen 0,33 und 0,45 | 0,90 | erfüllt, 0,403 |
| W2 Ü2, 256: B mehr als A | 0,70 | erfüllt, 31 gegen 15, p < 0,001 |
| W3 Ü2, 256: C mehr als A | 0,65 | verfehlt, 14 gegen 15 |
| W4 Ü1, 1024: A zwischen 0,0003 und 0,003 | 0,70 | erfüllt, 0,00079 |
| W5 Ü1, 1024: B weniger als A | 0,70 | erfüllt, 8 gegen 13, nicht signifikant (p = 0,38) |
| W6 Ü1, 1024: D weniger als A | 0,60 | erfüllt, 0 gegen 13, p = 0,0002 |
| W7 Ü1, 1024: C höchstens so viel wie A | 0,55 | erfüllt, 6 gegen 13, p = 0,09 |
| W8 Kernfrage für B oder C mit ja | 0,35 | verfehlt. B ist bei Ü2 besser, erreicht bei Ü1 aber nur 0,62 · A (Schwelle 0,8). C ist bei Ü2 nicht besser. |
| W9 neue 2x-Lösungen unter A kopieren zu weniger als 20 Prozent | 0,75 | erfüllt, 0 von 13 |

## Deutung, vorläufig

1. Die Regeln tauschen einen Vorteil gegen einen anderen:
   - Neutrale Annahme (A) trägt den ersten Übergang vom Kopierer zu 2x. Ohne Drift (D) gelingt er nie, mit reiner Verbesserung (B) seltener. Das passt zu Stufe 2b, wo neutrale Annahme die Überquerung trug.
   - Beim zweiten Übergang von 2x zu 3x schadet dieselbe Drift. D schafft 40 Prozent in 256 Versuchen, A nur 1,7 Prozent, und A findet nach den ersten 256 Versuchen nichts mehr.
   - B liegt bei beiden Übergängen dazwischen.
   - Das Zählen richtiger Eingaben (C) bringt keinen Vorteil.
2. Der Kopierbefund ist jetzt breiter. Keine der 27 neu aus Geburtserbgut gelernten 2x-Lösungen kopiert, unter drei Regeln und in beiden Ausrichtungen. Die 850 Lösungen aus Ü2 kopieren ebenfalls nicht. Das sagt aber wenig, denn sie stammen von 2x-Lösungen ab, die schon nicht kopierten. In diesem Aufbau entstehen 2x-Lösungen offenbar regelmäßig durch Umbau des Kopierapparats, gleich mit welcher Annahmeregel. Das gilt für die hier gefundenen Lösungen. Ob es verträgliche Programme gibt, die genetisch rechnen und kopieren, ist weiter offen.
3. Eine mögliche Ursache, noch ungeprüft: Beim Prüfen liegt das Programm ab Zelle 64, und beide Köpfe starten auf den Datenzellen mit x. Beim Kopieren in der Suppe liegt das Programm ab Zelle 0, und die Köpfe starten auf dem Programm selbst. Dieselbe Schleife arbeitet also in zwei verschiedenen Umgebungen. Am einfachsten ist es offenbar, die Kopierschleife zur Rechenschleife umzubauen.

## Grenzen

Ein Seed und ein Checkpoint. In Ü2 stammen die Startprogramme von nur 14 Lösungen. Die Zahlen der ersten 128 Leben waren vor dem Hauptlauf bekannt (Nachtrag). Die Kernfrage bezieht sich auf das Budget von 1024 Versuchen. Bei 256 Versuchen ist das Bild gleich: B erreicht bei Ü1 2 gegen 3.

## Folgerung für Fassung 4, zur Entscheidung

Eine andere Annahmeregel allein löst das Problem nicht. Wichtiger scheint, ob Rechnen und Kopieren in einem Programm zusammengehen. Zwei Prüfungen lägen nahe:
- offline mit Handprogrammen klären, ob es überhaupt kopierfähige Programme gibt, die 2x genetisch rechnen;
- prüfen, ob die verschiedene Lage beim Prüfen und beim Kopieren der Grund für den Konflikt ist.
