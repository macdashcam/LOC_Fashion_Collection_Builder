

import csv
import html
import re
from pathlib import Path

CSV_FILE = "C:/Users/macke/Documents/umich/collectionbuilder_fashion/_data/collectionbuilder_metadata.csv"   # change to your CSV's path, e.g. "_data/metadata.csv"

PAREN = re.compile(r"^(.*?)\s*\((https?://[^\s]+)\)\s*$")

def to_link(entry):
    entry = entry.strip()
    if not entry or entry.startswith("<a "):
        return entry
    m = PAREN.match(entry)
    if not m:
        return entry                      # not "Title (URL)", leave it alone
    title, url = m.group(1).strip(), m.group(2).strip()
    safe = html.escape(title or url, quote=False).replace(";", ",")
    return f'<a href="{url}" target="_blank" rel="noopener">{safe}</a>'

with open(CSV_FILE, newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    rows = list(reader)

col = rows[0].index("featured_in")
for row in rows[1:]:
    if len(row) > col and row[col].strip():
        row[col] = ";".join(to_link(e) for e in row[col].split(";") if e.strip())

with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)