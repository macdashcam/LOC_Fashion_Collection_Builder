import csv
import html
import shutil
import time
import requests

CSV_FILE = "C:\\Users\\macke\\Documents\\umich\\collectionbuilder_fashion\\_data\\collectionbuilder_metadata.csv"   # change to your CSV's path, e.g. "_data/metadata.csv"
BACKUP = CSV_FILE + ".bak"

def to_link(entry):
    entry = entry.strip()
    if not entry or entry.startswith("<a "):      # empty or already a link
        return entry
    if "|" in entry:                              # "Title|URL"
        title, url = entry.rsplit("|", 1)
        title, url = title.strip(), url.strip()
    elif entry.startswith("http"):                # bare URL
        title, url = entry, entry
    else:                                         # title only, nothing to link
        return html.escape(entry, quote=False)
    if not url.startswith("http"):
        return html.escape(entry, quote=False)
    safe = html.escape(title, quote=False).replace(";", ",")
    return f'<a href="{url}" target="_blank" rel="noopener">{safe}</a>'

if not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0:
    raise SystemExit(f"{CSV_FILE} is missing or empty. Check the path.")

if not os.path.exists(BACKUP):                    # never overwrite a backup
    shutil.copyfile(CSV_FILE, BACKUP)

with open(CSV_FILE, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    rows = list(reader)

changed = 0
for row in rows:
    raw = (row.get("featured_in") or "").strip()
    if not raw:
        continue
    row["featured_in"] = ";".join(to_link(e) for e in raw.split(";") if e.strip())
    changed += 1

TMP = CSV_FILE + ".tmp"
with open(TMP, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)
os.replace(TMP, CSV_FILE)

print(f"Converted featured_in in {changed} of {len(rows)} rows. Backup: {BACKUP}")