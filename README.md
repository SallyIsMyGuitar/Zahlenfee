<img src="icon.png" alt="Symbol der Zahlenfee" width="96">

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

**Die Sprechblase fehlt?** Dann findet das Spiel keine deutsche Stimme auf dem Gerät. In den iPad-Einstellungen lässt sich unter „Bedienungshilfen“ bei den gesprochenen Inhalten eine deutsche Stimme laden. Ohne Stimme funktioniert alles andere wie gewohnt.

## Für Lehrkräfte und Eltern

Der Korbinhalt bestimmt die Schwierigkeit. Wer Obst verliert, bekommt also wieder leichtere Aufgaben.

| Zahlenraum | Obst im Korb | Aufgaben |
|---|---|---|
| 10 | 0 bis 3 | bis 6 |
| 10 | 4 bis 6 | bis 10 |
| 10 | 7 bis 9 | nur mit 7 bis 10 als Summe oder Ausgangszahl |
| 20 | 0 bis 4 | bis 20 ohne Zehnerübergang |
| 20 | 5 bis 9 | bis 20 mit Zehnerübergang |

- **Falsche Antworten** bilden typische Fehler ab: um 1 verzählt, Plus und Minus verwechselt oder einen Zehner vergessen.
- **Hilfe:** Nach 2 Fehlern bei derselben Aufgabe erscheint ein Zehner- oder Zwanzigerfeld.
- **Kein Lernstand:** Das Spiel speichert keine Ergebnisse. Jede Runde beginnt mit leerem Korb.

## Barrierefreiheit

- Aufgaben lassen sich vorlesen, wenn eine deutsche Stimme auf dem Gerät liegt.
- Ist am Gerät „Bewegung reduzieren“ eingeschaltet, entfallen Animationen und Glitzer.
- Die Knöpfe haben Beschriftungen für Bildschirmleser.

## Datenschutz

Das Spiel hat keine Anmeldung und kein Tracking. Es speichert nichts und bindet keine fremden Dienste ein. Zum Vorlesen dienen nur Stimmen, die auf dem Gerät liegen. Beim Aufruf der Seite verarbeitet GitHub als Hoster die IP-Adresse.

## Technik

- Das ganze Spiel steckt in `index.html`, ohne Build und ohne Bibliotheken. Zum Ausprobieren die Datei im Browser öffnen.
- Die Grafik besteht aus SVG. Musik und Klänge entstehen live mit Web Audio, es gibt keine Audiodateien.
- Im Skript lassen sich Korbgröße (`GOAL`, höchstens 10) und Hilfe (`HELP_AFTER`, Fehler bis zum Punktefeld) einstellen.
- Änderungen in `main` gehen über GitHub Pages automatisch online.
