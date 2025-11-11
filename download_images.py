import os, requests, shutil

os.makedirs('assets/images', exist_ok=True)

images = {
    'hero.jpg': 'https://upload.wikimedia.org/wikipedia/commons/f/f3/Organic_agriculture_field.jpg',
    'overview.jpg': 'https://upload.wikimedia.org/wikipedia/commons/0/0c/Organic_farm_garden.jpg',
    'history.jpg': 'https://upload.wikimedia.org/wikipedia/commons/3/3a/Sir_Albert_Howard.jpg',
    'methods1.jpg': 'https://upload.wikimedia.org/wikipedia/commons/0/0d/Compost_heap.jpg',
    'methods2.jpg': 'https://upload.wikimedia.org/wikipedia/commons/a/ab/Intercropping_maize_beans.jpg',
    'standards.jpg': 'https://upload.wikimedia.org/wikipedia/commons/e/e7/USDA_organic_seal.svg',
    'impacts.jpg': 'https://upload.wikimedia.org/wikipedia/commons/1/12/Biodiversity_field.jpg',
    'benefits.jpg': 'https://upload.wikimedia.org/wikipedia/commons/8/83/Organic_farming_in_India.jpg',
    'economics.jpg': 'https://upload.wikimedia.org/wikipedia/commons/3/33/Farmers_market_produce.jpg'
}

for name, url in images.items():
    print(f"Downloading {name}...")
    r = requests.get(url, stream=True)
    if r.status_code == 200:
        with open(f"assets/images/{name}", "wb") as f:
            shutil.copyfileobj(r.raw, f)
    else:
        print(f"Failed to download {name}")
print("✅ All images downloaded successfully!")
