"""Stream the Met's public catalog locally and keep a reproducible sample."""
import csv
import random
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import requests

SOURCE = "https://media.githubusercontent.com/media/metmuseum/openaccess/master/MetObjects.csv"
TARGET = Path(__file__).parent / "data/artworks.csv"


def download(path):
    with requests.get(SOURCE, stream=True, timeout=120) as response:
        response.raise_for_status()
        with path.open("wb") as output:
            for chunk in response.iter_content(1024 * 1024):
                output.write(chunk)


def classify(row):
    kind = row["Classification"].lower()
    if "ceramic" in kind:
        return "clay"
    if "textile" in kind or "tapestr" in kind:
        return "fiber"
    if "flower" in row["Title"].lower() and "Flowers" in row["Tags"].split("|"):
        return "nature"
    return None


def select_rows(path):
    samples = {"clay": [], "fiber": [], "nature": []}
    total = 0
    local_objects = []
    with path.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            total += 1
            if row["Culture"] == "Vietnam" and classify(row) == "clay" and row["Is Public Domain"] == "True" and not row["Title"] and row["Object Name"] and row["Medium"]:
                local_objects.append(dict(artwork_id=row["Object ID"], category_id="clay", title=row["Object Name"], origin="Vietnam", period=row["Object Date"] or "Undated", medium=row["Medium"].strip(), record="https://www.metmuseum.org/art/collection/search/" + row["Object ID"]))
            if row["Is Public Domain"] != "True" or not row["Title"] or not row["Medium"]:
                continue
            theme = classify(row)
            if theme:
                number = row["Object ID"]
                samples[theme].append(dict(artwork_id=number, category_id=theme, title=row["Title"],
                    origin=row["Culture"] or row["Country"] or "Unspecified",
                    period=row["Object Date"] or "Undated", medium=row["Medium"],
                    record="https://www.metmuseum.org/art/collection/search/" + number))
    rng = random.Random(6301)
    rows = []
    for theme, group in samples.items():
        print(theme, len(group), "eligible")
        chosen = rng.sample(group, 100)
        if theme == "clay":
            vietnam = local_objects.copy()
            for item in group:
                if item["origin"].lower().startswith("viet") and item not in chosen:
                    vietnam.append(item)
            print("Vietnam available",len(vietnam))
            for i, item in enumerate(vietnam[:5]):
                chosen[-1-i] = item
        rows.extend(chosen)
    print(total, "read;", total-len(rows), "excluded;", len(rows), "retained")
    return rows


def refresh(path):
    rows = select_rows(path)
    temp = TARGET.with_suffix(".tmp")
    with temp.open("w", encoding="utf8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    temp.replace(TARGET)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        refresh(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as folder:
            source = Path(folder) / "MetObjects.csv"
            download(source)
            refresh(source)
