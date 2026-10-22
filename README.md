# Ursuppe mit lernenden Einheiten

Privates Arbeitsarchiv. Nicht veröffentlicht.

Untersucht wird, ob Replikatoren in einer BFF-Ursuppe, die während ihres Lebens lernen, Rechenaufgaben besser erschließen als Replikatoren ohne Lernen. Die Suppe ist ein numba-Nachbau von cubff mit Nischen, seltenem Austausch zwischen ihnen und einer Aufgabenleiter.

## Arbeitsweise

- Vor jeder Rechnung steht eine Datei `*_VORHERSAGE.md` mit Zeitpunkt, Verfahren, Parametern und Vorhersagen mit subjektiver Wahrscheinlichkeit.
- Das Ergebnis steht in `*_ERGEBNIS.md`. Nachträgliche Ergänzungen sind als Nachtrag gekennzeichnet.
- Fehlgeschlagene und abgebrochene Läufe bleiben erhalten.
- Korrekturen sind neue Fassungen mit Korrekturhinweis.

## Wichtige Dateien

- `soup2b_lern.py`: Suppe mit Lerner, Stufe 2b, unverändert.
- `soup3.py`: Stufe 3, ohne Zeitplan Byte für Byte gleich zu `soup2b_lern.py`. Neu sind der Zeitplan der Aufgaben je Nische, die Neuberechnung beim Aufgabenwechsel, die Stufen 8 bis 11 und Schrittzähler.
- `lernbar.py`: Offline-Messung der Lernbarkeit.
- `stufe3_ENTWURF.md`: Entwurf der Stufe 3.
- `scope_ml_ki.md`, `literaturabgleich.md`, `modell_luecken.md`: Einordnung und Literatur.
- `aus_artefakten/`: Dateien, die vorher nur im Artefaktspeicher lagen, darunter die Übergabe vom 18.10.2026, die Colab-Notebooks und der cubff-Patch.

## Stand am 22.10.2026

- Stufe 2b ist abgeschlossen. Lernen führt zur genetischen Übernahme von x + 1, nicht von 2x.
- Stufe 3: Die Vorarbeiten sind bestanden. Der Vorlauf ergab zu wenig Signal. Drei Ursachenprüfungen zeigen:
  - Gelernte 2x-Lösungen können sich nicht kopieren.
  - Die Annahmeregel des Lerners trägt den ersten Schritt zu 2x und behindert den zweiten zu 3x.
  - Keine der verglichenen Regeln ist bei beiden Schritten besser.
  Siehe `stufe3_*_ERGEBNIS.md`.

## Daten

`.npy` und `.npz` (Checkpoints und Rohdaten, etwa 1,9 GB) sind noch nicht im Repository. Der LFS-Upload am 22.10.2026 scheiterte am LFS-Budget des Kontos. Die Daten liegen lokal in `C:\Users\joach\Documents\ursuppe_2b`. Die Regeln für LFS stehen schon in `.gitattributes`. numba-Caches sind ausgeschlossen.
