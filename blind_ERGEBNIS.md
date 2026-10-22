# Ergebnis: Lerner gegen blinde Suche (Offline)

Vorhersage: blind_VORHERSAGE.md, vor der Rechnung geschrieben. Gerechnet am 19.10.2026, 28 Minuten. Rohdaten: blind_roh.npz (lokal).
49152 Leben aus der 2x-Nische von lern256_A_L256, Checkpoint 8192, gleiche Seeds für alle drei Verfahren, 4096 Ausführungsschritte, bis zu 10240 Vorschläge je Leben.

## Treffer (volle 2x-Lösung)
L Lerner: 52 bei 2560 Vorschlägen, 173 bei 10240.
W blinder Zufallsweg (jede Änderung angenommen): 0 und 1.
V unabhängige Varianten (1 bis 4 Ersetzungen am Startprogramm): 0 und 2.
Treffer je 1e9 ausgeführte Schritte, bis 2560 / bis 10240 Vorschläge: L 0.094 / 0.088, W 0.0000 / 0.0006, V 0.0000 / 0.0008.
Ausgeführte Schritte je Vorschlag im Mittel: L 3900, W 3174, V 4843.

Zählregel (im Code geprüft): Bei allen drei Verfahren endet ein Leben, sobald irgendein Kandidat 2x auf allen 16 Eingaben löst, und dieser erste Treffer wird gezählt. Ein Fund kann also nicht durch spätere Änderungen aus der Statistik verschwinden.

## Verhältnisse
Unmittelbare Trefferverhältnisse bei 10240 Vorschlägen: L / W = 173 / 1 = 173, L / V = 173 / 2 = 86,5. Bei 2560 Vorschlägen haben W und V keinen Treffer, das unmittelbare Verhältnis ist dort nicht bestimmt.
Bayessche Zusammenfassung: Median und 95 %-Glaubwürdigkeitsintervall des Verhältnisses aus Jeffreys-Posteriorverteilungen Beta(k + 0,5; n - k + 0,5) je Verfahren, mit n = 49152 Leben. Die 3 Leben eines Bandes gelten dabei als unabhängig, das ist eine Vereinfachung.
L / W bei 2560: Median 229, Intervall [20; sehr groß]. Bei 10240: Median 146 [37; 1608].
L / V bei 2560: Median 230, Intervall [20; sehr groß]. Bei 10240: Median 80 [27; 416].

## Vorhersagen
BL0 (L wiederholt 52 und 173, P 0,97): eingetroffen.
BL1 (L besser als W bei 2560, P 0,80): eingetroffen, die untere Intervallgrenze liegt weit über 1,5.
BL2 (L besser als V bei 2560, P 0,60): eingetroffen.
BL3 (L auch je Schritt besser als W und V, P 0,70): eingetroffen.

## Lesart (Fassung 2, nach Review am 19.10.2026)
Unter den geprüften Bedingungen erhöht die Annahmeregel "nicht weniger korrekte Bits" die Wahrscheinlichkeit, innerhalb eines festen Suchbudgets eine vollständige 2x-Lösung zu finden, erheblich. Das gilt gegenüber einem ungerichteten Zufallsweg und gegenüber der gewählten Suche mit unabhängigen Varianten, je Vorschlag und je Rechenschritt. Der Einwand, Lernen bekomme einfach mehr Versuche, ist damit für diese beiden Kontrollen beantwortet.
Eine mögliche Erklärung, nicht gezeigt: Die Regel bewahrt nützliche Programmteile, während der Zufallsweg sie nach einigen hundert angenommenen Änderungen verliert. Die Regel lässt neutrale und verbessernde Änderungen zu. Welcher Anteil davon entscheidend ist, folgt aus dem Vergleich nicht.
Dass V 2 Treffer findet, zeigt: Mit 4096 Schritten gibt es von einzelnen Startprogrammen aus 2x-Lösungen in höchstens 4 Ersetzungen Abstand. Sie sind aber sehr selten. Der frühere Talscan mit 512 Schritten gilt weiterhin nur für die Grenze 512.
Einordnung: Das betrifft nur die Suche innerhalb eines Lebens. Ob Lernen die Evolution des Erbguts dauerhaft voranbringt, ist eine getrennte Frage.

## Korrekturhinweis
Fassung 1 nannte 146 und 80 ohne Hinweis, dass es Posterior-Mediane sind, und gab die mechanistische Erklärung als Lesart aus. Fassung 1 bleibt als frühere Artefaktversion erhalten.
