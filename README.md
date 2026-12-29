# Zahlenfee

Lernspiel für die 1. Klasse mit Plus- und Minusaufgaben, gemacht für das iPad (hoch und quer).

**Spielen:** https://sallyismyguitar.github.io/Zahlenfee/

Die Fee hat ihre Zauberkraft verloren und ihr Garten liegt in der Dämmerung. Jede richtige Antwort zaubert ein Obst in ihren Korb, jede falsche nimmt eins wieder heraus. Mit jeder Frucht werden Fee, Garten und Musik lebendiger. Mit 10 Früchten ist der Korb voll und das Spiel gewonnen.

## Bedienung

1. Auf einen Fliegenpilz tippen: **10** oder **20** wählt den Zahlenraum.
2. Auf die Blume mit dem richtigen Ergebnis tippen.
3. Nach dem Sieg wieder einen Pilz antippen, um neu zu spielen.

| Knopf | Wirkung |
|---|---|
| Haus | zurück zur Auswahl, der Korb wird geleert |
| Note | Musik an oder aus |
| Lautsprecher | Klänge und Stimme an oder aus |
| Sprechblase | liest die Aufgabe vor |

## Aufgaben

Der Korbinhalt bestimmt die Schwierigkeit. Wer Obst verliert, bekommt also wieder leichtere Aufgaben.

| Zahlenraum | Obst im Korb | Aufgaben |
|---|---|---|
| 10 | 0 bis 3 | bis 6 |
| 10 | 4 bis 6 | bis 10 |
| 10 | 7 bis 9 | nur mit 7 bis 10 als Summe oder Ausgangszahl |
| 20 | 0 bis 4 | bis 20 ohne Zehnerübergang |
| 20 | 5 bis 9 | bis 20 mit Zehnerübergang |

Die falschen Antworten bilden typische Fehler ab, zum Beispiel um 1 verzählt oder Plus und Minus verwechselt. Nach 2 Fehlern bei derselben Aufgabe erscheint ein Zehner- oder Zwanzigerfeld.

## Klang

Musik und Klänge entstehen live im Browser (Web Audio), es gibt keine Audiodateien. Zum Vorlesen dient die deutsche Stimme des Geräts. Ist keine auf dem Gerät installiert, bleibt das Spiel ohne Stimme und die Sprechblase ist ausgeblendet.

## Technik

- Alles steckt in `index.html`, ohne Build und ohne Bibliotheken. `icon.png` ist das Symbol für den Home-Bildschirm.
- Zum Ausprobieren `index.html` im Browser öffnen.
- Im Skript lassen sich Korbgröße (`GOAL`, höchstens 10) und Hilfe (`HELP_AFTER`) einstellen.
- Änderungen in `main` gehen über GitHub Pages automatisch online.

## Datenschutz

Das Spiel hat keine Anmeldung und kein Tracking. Es speichert nichts und bindet keine fremden Dienste ein. Beim Aufruf der Seite verarbeitet GitHub als Hoster die IP-Adresse.
