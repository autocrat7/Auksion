import os
import time
import json
import urllib.request
from pathlib import Path

SAVE_DIR = Path(__file__).resolve().parent / "app" / "static" / "images" / "cars"
SAVE_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {'User-Agent': 'ModernCarsAuction/1.0 (test@auction.uz)'}

CARS = [
    {"slug": "mercedes_g63", "title": "Mercedes-Benz_G-Class"},
    {"slug": "mercedes_s_class", "title": "Mercedes-Benz_S-Class_(W223)"},
    {"slug": "bmw_m5", "title": "BMW_M5"},
    {"slug": "bmw_x7", "title": "BMW_X7"},
    {"slug": "porsche_taycan", "title": "Porsche_Taycan"},
    {"slug": "porsche_911", "title": "Porsche_911_(992)"},
    {"slug": "zeekr_001", "title": "Zeekr_001"},
    {"slug": "tesla_cybertruck", "title": "Tesla_Cybertruck"},
    {"slug": "tesla_model_s", "title": "Tesla_Model_S"},
    {"slug": "range_rover", "title": "Range_Rover"},
    {"slug": "audi_etron_gt", "title": "Audi_e-tron_GT"},
    {"slug": "corvette_c8", "title": "Chevrolet_Corvette_(C8)"},
    {"slug": "yangwang_u8", "title": "Yangwang_U8"},
    {"slug": "li_l9", "title": "Li_Auto_L9"}
]

def fetch_image(item):
    slug = item["slug"]
    wiki_title = item["title"]
    target = SAVE_DIR / f"{slug}.jpg"
    
    if target.exists() and target.stat().st_size > 10000:
        print(f"Already exists: {slug}")
        return True
        
    api_url = f"https://en.wikipedia.org/w/api.php?action=query&titles={wiki_title}&prop=pageimages&format=json&pithumbsize=1000"
    try:
        req = urllib.request.Request(api_url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode())
        pages = data.get("query", {}).get("pages", {})
        thumb = None
        for pid, p in pages.items():
            if "thumbnail" in p:
                thumb = p["thumbnail"]["source"]
                break
        
        if not thumb:
            print(f"No thumbnail found for {slug} ({wiki_title})")
            return False
            
        print(f"Downloading {slug} from {thumb[:60]}...")
        img_req = urllib.request.Request(thumb, headers=HEADERS)
        with urllib.request.urlopen(img_req, timeout=20) as img_resp:
            content = img_resp.read()
            with open(target, "wb") as f:
                f.write(content)
        print(f"Successfully saved {slug}.jpg ({len(content)} bytes)")
        return True
    except Exception as e:
        print(f"Failed {slug}: {e}")
        return False

for item in CARS:
    fetch_image(item)
    time.sleep(1.2)

print("Done downloading modern cars images.")
