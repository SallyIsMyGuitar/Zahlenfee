# Zahlenfee

Lernspiel für die 1. Klasse mit Plus- und Minusaufgaben im Zahlenraum 10 oder 20, gemacht für das iPad.

**[Jetzt spielen](https://sallyismyguitar.github.io/Zahlenfee/)** – direkt im Browser, ohne Anmeldung

![Spielszene: Fee im Zaubergarten mit einer Rechenaufgabe, drei Zahlenblumen und einem Korb mit Obst](screenshot.png)

## So funktioniert es

Die Fee hat ihre Zauberkraft verloren und ihr Garten liegt in der Dämmerung. Jede richtige Antwort zaubert ein Obst in den Korb, jede falsche nimmt eins wieder heraus. Mit jeder Frucht werden Fee, Garten und Musik lebendiger. Bei 10 Früchten ist das Spiel gewonnen.

1. Auf einen Fliegenpilz tippen: **10** oder **20** wählt den Zahlenraum.
2. Auf die Blume mit dem richtigen Ergebnis tippen.
3. Nach dem Sieg wieder einen Pilz antippen, um neu zu spielen.

| Knopf | Wirkung |
|---|---|
| Haus | zurück zur Auswahl, der Korb wird geleert |
| Note | Musik an oder aus |
| Lautsprecher | Klänge und Stimme an oder aus |
| Sprechblase | liest die Aufgabe vor |

## Auf dem iPad einrichten

1. Das Spiel in Safari öffnen.
2. Auf **Teilen** und dann auf **Zum Home-Bildschirm** tippen. Das Spiel startet danach wie eine App.

Das Spiel passt sich an Hoch- und Querformat an.

## Für Lehrkräfte und Eltern

Der Korbinhalt bestimmt die Schwierigkeit. Wer Obst verliert, bekommt also wieder leichtere Aufgaben.

| Zahlenraum | Obst im Korb | Aufgaben |
|---|---|---|
| 10 | 0 bis 3 | bis 6 |
| 10 | 4 bis 6 | bis 10 |
| 10 | 7 bis 9 | nur mit 7 bis 10 als Summe oder Ausgangszahl |
| 20 | 0 bis 4 | bis 20 ohne Zehnerübergang |
| 20 | 5 bis 9 | bis 20 mit Zehnerübergang |

- **Aufgaben mit 1** (wie 6 + 1, 1 + 6 oder 6 − 1) kommen nur sehr selten vor.
- **Falsche Antworten** bilden typische Fehler ab: um 1 verzählt, Plus und Minus verwechselt oder einen Zehner vergessen.
- **Hilfe:** Nach 2 Fehlern bei derselben Aufgabe erscheint ein Zehner- oder Zwanzigerfeld.
- **Kein Lernstand:** Das Spiel speichert keine Ergebnisse. Jede Runde beginnt mit leerem Korb.

## Barrierefreiheit

- Aufgaben lassen sich mit der Sprechblase vorlesen.
- Ist am Gerät „Bewegung reduzieren“ eingeschaltet, entfallen Animationen und Glitzer.
- Die Knöpfe haben Beschriftungen für Bildschirmleser.

## Datenschutz

Das Spiel hat keine Anmeldung und kein Tracking. Es speichert nichts und bindet keine fremden Dienste ein. Die Ansagen sind fertige Audiodateien und kommen von derselben Adresse wie das Spiel. Nur wenn eine Datei fehlt, liest eine deutsche Stimme vor, die auf dem Gerät liegt. Beim Aufruf der Seite verarbeitet GitHub als Hoster die IP-Adresse.

## Technik

- Das ganze Spiel steckt in `index.html`, ohne Build und ohne Bibliotheken. Zum Ausprobieren im Ordner `python3 -m http.server` starten und `http://localhost:8000` öffnen. Direkt als Datei geöffnet läuft das Spiel auch, dann aber nur mit der Gerätestimme.
- Die Grafik besteht aus SVG. Musik und Klänge entstehen live mit Web Audio.
- Die Ansagen liegen in `stimme/`, eine Datei je Aufgabe: `8p5.mp3` ist „acht plus fünf“, `17m9.mp3` ist „siebzehn minus neun“. Erstellt mit fobizz (KI-Stimme „Seraphina“).
- Im Skript lassen sich Korbgröße (`GOAL`, höchstens 10) und Hilfe (`HELP_AFTER`, Fehler bis zum Punktefeld) einstellen.
- Änderungen in `main` gehen über GitHub Pages automatisch online. Eine GitHub Action setzt dabei die Versionsnummer, die unten rechts auf dem Startbildschirm steht: `2026.12.30`, bei weiteren Veröffentlichungen am selben Tag `2026.12.30-a`, `2026.12.30-b` und so weiter.
