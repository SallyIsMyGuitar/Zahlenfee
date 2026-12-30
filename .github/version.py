"""Setzt die Versionsnummer in index.html: 2026.12.30, am selben Tag danach 2026.12.30-a, -b, -c ..."""
import re
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

FIELD = re.compile(r'(<p id="version"[^>]*>)([^<]*)(</p>)')


def next_version(current, today):
    day, _, letter = current.strip().partition('-')
    if day != today:
        return today
    if letter == 'z':
        sys.exit('Mehr als 27 Deploys an einem Tag: Es gibt keinen Buchstaben mehr.')
    return f"{today}-{chr(ord(letter) + 1) if letter else 'a'}"


if __name__ == '__main__':
    page = Path('index.html')
    html = page.read_text(encoding='utf-8')
    found = FIELD.findall(html)
    if len(found) != 1:
        sys.exit('In index.html muss es genau ein <p id="version"> geben.')
    version = next_version(found[0][1], datetime.now(ZoneInfo('Europe/Berlin')).strftime('%Y.%m.%d'))
    page.write_text(FIELD.sub(lambda m: m[1] + version + m[3], html), encoding='utf-8')
    print(version)
