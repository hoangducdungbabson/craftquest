"""Optional refresh for a few public-domain previews, run locally."""
from pathlib import Path
import requests
import time

for number in [37449,37450,37451,37452,37540,14101,11205,42462]:
    try:
        obj = requests.get("https://collectionapi.metmuseum.org/public/collection/v1/objects/"+str(number),timeout=15).json()
        url = obj["primaryImageSmall"]
        if obj["isPublicDomain"] and url.startswith("https://images.metmuseum.org/"):
            photo = requests.get(url,timeout=15)
            print(number,photo.status_code,len(photo.content),flush=True)
            if photo.ok and photo.content.startswith(b"\xff\xd8") and len(photo.content)<=2500000:
                folder = Path(__file__).parent/"previews"
                folder.mkdir(exist_ok=True)
                (folder/(str(number)+".jpg")).write_bytes(photo.content)
    except (ValueError,requests.RequestException,KeyError):
        print("Skipped",number)
    time.sleep(1)
