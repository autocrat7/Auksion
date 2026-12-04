import os
import json
import urllib.request
from pathlib import Path

SAVE_DIR = Path(__file__).resolve().parent / "app" / "static" / "images" / "cars"
SAVE_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {'User-Agent': 'CarAuctionApp/1.0 (contact@devops-auction.uz)'}

CARS_TO_FETCH = [
    {"slug": "cobalt", "title": "Chevrolet_Cobalt"},
    {"slug": "gentra", "title": "Chevrolet_Lacetti"},
    {"slug": "matiz", "title": "Daewoo_Matiz"},
    {"slug": "nexia", "title": "Daewoo_Nexia"},
    {"slug": "tracker", "title": "Chevrolet_Tracker_(2019)"},
    {"slug": "malibu", "title": "Chevrolet_Malibu"},
    {"slug": "onix", "title": "Chevrolet_Onix"},
    {"slug": "trailblazer", "title": "Chevrolet_Trailblazer_(crossover)"},
    {"slug": "tahoe", "title": "Chevrolet_Tahoe"},
    {"slug": "damas", "title": "Daewoo_Damas"},
    {"slug": "byd_song_plus", "title": "BYD_Song_Plus"},
    {"slug": "byd_chazor", "title": "BYD_Destroyer_05"},
    {"slug": "byd_han", "title": "BYD_Han"},
    {"slug": "kia_k5", "title": "Kia_K5"},
    {"slug": "kia_sportage", "title": "Kia_Sportage"},
    {"slug": "hyundai_santa_fe", "title": "Hyundai_Santa_Fe"},
    {"slug": "toyota_camry", "title": "Toyota_Camry"},
    {"slug": "land_cruiser", "title": "Toyota_Land_Cruiser"},
    {"slug": "chery_tiggo_7", "title": "Chery_Tiggo_7"},
    {"slug": "hongqi_eqm5", "title": "Hongqi_E-QM5"},
    {"slug": "dongfeng_mage", "title": "Aeolus_Haoji"},
    {"slug": "baic_bj60", "title": "BAIC_BJ60"},
]

def fetch_wiki_image(wiki_title, slug):
    target_path = SAVE_DIR / f"{slug}.jpg"
    if target_path.exists() and target_path.stat().st_size > 5000:
        print(f"[EXISTS] {slug} ({target_path.stat().st_size} bytes)")
        return True

    api_url = f"https://en.wikipedia.org/w/api.php?action=query&titles={wiki_title}&prop=pageimages&format=json&pithumbsize=900"
    try:
        req = urllib.request.Request(api_url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = json.loads(resp.read().decode())
        
        pages = data.get("query", {}).get("pages", {})
        thumb_url = None
        for pid, pdata in pages.items():
            if "thumbnail" in pdata:
                thumb_url = pdata["thumbnail"]["source"]
                break
        
        if not thumb_url:
            print(f"[NO THUMB] {slug} ({wiki_title})")
            return False
        
        img_req = urllib.request.Request(thumb_url, headers=HEADERS)
        with urllib.request.urlopen(img_req, timeout=15) as img_resp:
            content = img_resp.read()
            with open(target_path, "wb") as f:
                f.write(content)
        print(f"[DOWNLOADED] {slug}: {len(content)} bytes")
        return True
    except Exception as e:
        print(f"[ERROR] {slug} ({wiki_title}): {e}")
        return False

def main():
    print("Starting authentic vehicle image downloader...")
    success = 0
    for car in CARS_TO_FETCH:
        if fetch_wiki_image(car["title"], car["slug"]):
            success += 1
    print(f"\nDone! Successfully saved {success}/{len(CARS_TO_FETCH)} car images in {SAVE_DIR}")

if __name__ == "__main__":
    main()
