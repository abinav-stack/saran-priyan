
import pandas as pd
import random

random.seed(42)

districts = ["Chennai", "Coimbatore", "Madurai", "Salem", "Thanjavur"]
crops = ["Paddy", "Wheat", "Sugarcane", "Maize", "Millets"]
seasons = ["Kharif", "Rabi"]

data = []

for i in range(1, 101):
    district = random.choice(districts)
    crop = random.choice(crops)
    season = random.choice(seasons)

    rainfall = random.randint(400, 1500)
    fertilizer = random.randint(40, 200)
    yield_qtl = round(random.uniform(10, 60), 2)

    data.append({
        "farm_id": f"FARM{i:03d}",
        "district": district,
        "crop": crop,
        "season": season,
        "rainfall_mm": rainfall,
        "fertilizer_kg": fertilizer,
        "yield_qtl": yield_qtl
    })

df = pd.DataFrame(data)

df.to_csv("data/crop_yield.csv", index=False)

print("Successfully created 100 farm records!")
print(df.head())
