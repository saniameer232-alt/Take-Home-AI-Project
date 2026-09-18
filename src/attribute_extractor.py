# CSV → har product ki description/reviews read → attributes extract → JSON file save
# Ye module description/reviews se automatically attributes nikalega
import pandas as pd
import json
from pathlib import Path

# Load dataset
df = pd.read_csv("data/amazon_dataset_curated.csv")

# Ye ek empty list banata hai.Is list mein hum har product ka extracted/structured data store karenge
products = []

# Dataset ki har row/product ko ek ek karke read karta hai.
for _, row in df.iterrows():

# Description + Reviews ko combine karna
    text = (row["description"] + " " + row["review_snippets"]).lower()

# Yahan hum product ke important attributes ko structured form mein collect kar rahe hain.
    attributes = {
        "waterproof": "waterproof" in text,
        "lightweight": "lightweight" in text,

        # Materials extract karna
        "materials": [
            x for x in ["synthetic", "mesh", "canvas", "rubber",
                        "stainless steel", "glass", "textile"]
            if x in text
        ],

        # Product ka use/purpose find karna.
        #  Yahan hum check kar rahe hain ke product kis kaam ke liye hai.
        "uses": [
            x for x in ["running", "walking", "casual", "camping",
                        "hiking", "skincare", "study", "home workouts"]
            if x in text
        ]
    }

# Jo information humne current product ke liye nikali hai, 
# usko products list mein add karo.
    products.append({
        "product_id": row["product_id"],
        "category": row["category"],
        "brand": row["brand"],
        "title": row["title"],
        "price_usd": row["price_usd"],
        "rating": row["average_rating"],
        "attributes": attributes
    })

# Create output folder
Path("outputs").mkdir(exist_ok=True)

# Save JSON
with open("outputs/extracted_attributes.json", "w") as f:
    json.dump(products, f, indent=4)

print("Attribute extraction completed!")
print("Products processed:", len(products))