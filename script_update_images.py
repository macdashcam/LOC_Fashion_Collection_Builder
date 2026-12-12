
import csv
import shutil
from pathlib import Path

# File locations
csv_path = Path("_data/collectionbuilder_metadata.csv")
objects_dir = Path("objects")

# Create a backup before making changes
backup_path = csv_path.with_suffix(".csv.bak")
shutil.copy2(csv_path, backup_path)

# Read existing metadata
with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    fieldnames = list(reader.fieldnames)
    records = list(reader)

# Add image fields if they don't already exist
new_fields = ["object_location", "image_small", "image_thumb"]

for field in new_fields:
    if field not in fieldnames:
        fieldnames.append(field)

# Populate image paths
missing_files = []

for record in records:
    filename = record["filename"].strip()

    if not filename:
        continue

    # Check that the image exists in the objects folder
    if not (objects_dir / filename).is_file():
        missing_files.append(filename)
        continue

    image_path = f"/objects/{filename}"

    record["object_location"] = image_path
    record["image_small"] = image_path
    record["image_thumb"] = image_path

# Stop if any image files are missing
if missing_files:
    print("These images were not found:")
    for filename in missing_files:
        print(filename)

    print("CSV was not updated. Your backup is:", backup_path)
else:
    # Write updated CSV
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    print(f"Updated {len(records)} records!")
    print("Added image paths to all matching records.")
    print("Backup saved to:", backup_path)
