# Is se 25 products ka amazon_dataset_curated.csv automatically create ho jayega.
# data folder ke andar automatically: amazon_dataset_curated.csv ban jayegi. ✅
import pandas as pd
from pathlib import Path


# ==========================================
# 1. Project and output path
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"

DATA_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = DATA_DIR / "amazon_dataset_curated.csv"


# ==========================================
# 2. Product dataset
# ==========================================

products = [

    # ---------------- FOOTWEAR ----------------

    {
        "product_id": "P001",
        "category": "footwear",
        "brand": "StormGuard",
        "title": "StormGuard Lightweight Waterproof Running Shoe",
        "description": (
            "Lightweight running shoe designed for trail and road running. "
            "Waterproof synthetic upper, breathable mesh lining, cushioned sole, "
            "and durable grip for wet conditions. Suitable for runners who need "
            "protection from rain."
        ),
        "price_usd": 89.50,
        "average_rating": 4.4,
        "num_reviews": 186,
        "review_snippets": (
            "Keeps my feet dry during rainy runs | "
            "Very light and comfortable | "
            "Grip is good on wet paths"
        ),
    },

    {
        "product_id": "P002",
        "category": "footwear",
        "brand": "TrailFox",
        "title": "TrailFox Lightweight Trail Runner",
        "description": (
            "Lightweight trail running shoe with breathable mesh upper, "
            "flexible sole, and rugged traction. Designed for trail running "
            "and outdoor workouts. Not specifically waterproof."
        ),
        "price_usd": 64.99,
        "average_rating": 4.3,
        "num_reviews": 142,
        "review_snippets": (
            "Very lightweight for long runs | "
            "Great trail grip | "
            "Feet get wet quickly in rain"
        ),
    },

    {
        "product_id": "P003",
        "category": "footwear",
        "brand": "UrbanStep",
        "title": "UrbanStep Canvas Sneaker",
        "description": (
            "Casual everyday sneaker with a lightweight canvas upper, "
            "rubber outsole, and simple low-top design. Comfortable for "
            "walking and casual wear."
        ),
        "price_usd": 49.99,
        "average_rating": 4.1,
        "num_reviews": 97,
        "review_snippets": (
            "Looks great with casual clothes | "
            "Comfortable for daily walking | "
            "Fabric got soaked in light rain"
        ),
    },

    {
        "product_id": "P004",
        "category": "footwear",
        "brand": "PeakRun",
        "title": "PeakRun Performance Running Shoe",
        "description": (
            "Performance running shoe with responsive foam cushioning, "
            "breathable engineered mesh, lightweight construction, and "
            "supportive heel. Intended for road running and training."
        ),
        "price_usd": 79.99,
        "average_rating": 4.5,
        "num_reviews": 231,
        "review_snippets": (
            "Excellent cushioning | "
            "Feels light during runs | "
            "Not suitable for rainy weather"
        ),
    },

    {
        "product_id": "P005",
        "category": "footwear",
        "brand": "CozyStep",
        "title": "CozyStep Everyday Slip-On",
        "description": (
            "Comfortable slip-on shoe with soft textile lining, flexible "
            "rubber sole, and easy pull-on design. Intended for casual "
            "everyday use and short walks."
        ),
        "price_usd": 39.99,
        "average_rating": 4.2,
        "num_reviews": 88,
        "review_snippets": (
            "Easy to put on | "
            "Very comfortable around the house | "
            "Sole feels durable"
        ),
    },


    # ---------------- ELECTRONICS ----------------

    {
        "product_id": "P006",
        "category": "electronics",
        "brand": "SonicPulse",
        "title": "SonicPulse Lite Wireless Earbuds",
        "description": (
            "Basic wireless earbuds with Bluetooth connectivity, compact "
            "charging case, touch controls, and up to 20 hours of total "
            "battery life. Designed for everyday listening and calls."
        ),
        "price_usd": 24.99,
        "average_rating": 4.2,
        "num_reviews": 318,
        "review_snippets": (
            "Simple to pair | "
            "Sound is good for the price | "
            "Battery lasts about 18 hours"
        ),
    },

    {
        "product_id": "P007",
        "category": "electronics",
        "brand": "SonicPulse",
        "title": "SonicPulse Pro Wireless Earbuds",
        "description": (
            "Premium wireless earbuds with active noise cancellation, "
            "Bluetooth connectivity, transparency mode, touch controls, "
            "and up to 30 hours of total battery life."
        ),
        "price_usd": 59.99,
        "average_rating": 4.5,
        "num_reviews": 412,
        "review_snippets": (
            "ANC works surprisingly well | "
            "Battery easily lasts a full day | "
            "Comfortable for commuting"
        ),
    },

    {
        "product_id": "P008",
        "category": "electronics",
        "brand": "SoundNest",
        "title": "SoundNest Mini Bluetooth Speaker",
        "description": (
            "Portable Bluetooth speaker with compact design, wireless "
            "connectivity, rechargeable battery, and balanced sound. "
            "Suitable for bedrooms, picnics, and small gatherings."
        ),
        "price_usd": 34.99,
        "average_rating": 4.3,
        "num_reviews": 205,
        "review_snippets": (
            "Easy to carry | "
            "Good sound for its size | "
            "Battery is decent"
        ),
    },

    {
        "product_id": "P009",
        "category": "electronics",
        "brand": "VisionTech",
        "title": "VisionTech Compact Webcam",
        "description": (
            "Full HD 1080p webcam with built-in microphone, USB connectivity, "
            "adjustable clip, and automatic light correction. Suitable for "
            "video calls, online classes, and remote work."
        ),
        "price_usd": 44.99,
        "average_rating": 4.4,
        "num_reviews": 176,
        "review_snippets": (
            "Clear image for meetings | "
            "Microphone works well | "
            "Easy USB setup"
        ),
    },


    # ---------------- HOME ----------------

    {
        "product_id": "P010",
        "category": "home",
        "brand": "HomeEase",
        "title": "HomeEase Memory Foam Pillow",
        "description": (
            "Supportive memory foam pillow with breathable cover and "
            "medium-firm feel. Designed for sleeping and relaxation. "
            "Removable washable cover."
        ),
        "price_usd": 32.99,
        "average_rating": 4.4,
        "num_reviews": 154,
        "review_snippets": (
            "Comfortable support | "
            "Cover washes easily | "
            "Great for a good night's sleep"
        ),
    },

    {
        "product_id": "P011",
        "category": "home",
        "brand": "WarmNest",
        "title": "WarmNest Weighted Throw Blanket",
        "description": (
            "Soft weighted blanket made with plush fabric and evenly "
            "distributed glass-bead filling. Designed for cozy relaxation "
            "on a sofa or bed."
        ),
        "price_usd": 54.99,
        "average_rating": 4.6,
        "num_reviews": 267,
        "review_snippets": (
            "Very cozy and soft | "
            "Weight feels evenly distributed | "
            "Great for relaxing"
        ),
    },

    {
        "product_id": "P012",
        "category": "home",
        "brand": "BrightLiving",
        "title": "BrightLiving LED Desk Lamp",
        "description": (
            "Adjustable LED desk lamp with three brightness levels, "
            "flexible neck, touch controls, and USB charging port. "
            "Suitable for study desks and home offices."
        ),
        "price_usd": 27.99,
        "average_rating": 4.3,
        "num_reviews": 119,
        "review_snippets": (
            "Bright enough for studying | "
            "Flexible neck is useful | "
            "USB port is convenient"
        ),
    },


    # ---------------- BEAUTY ----------------

    {
        "product_id": "P013",
        "category": "beauty",
        "brand": "PureGlow",
        "title": "PureGlow Hydrating Face Moisturizer",
        "description": (
            "Lightweight daily face moisturizer with aloe vera, "
            "hyaluronic acid, and vitamin E. Designed to hydrate normal "
            "and dry skin without a heavy feel."
        ),
        "price_usd": 18.99,
        "average_rating": 4.4,
        "num_reviews": 289,
        "review_snippets": (
            "Feels lightweight | "
            "Skin feels hydrated | "
            "Absorbs quickly"
        ),
    },

    {
        "product_id": "P014",
        "category": "beauty",
        "brand": "GlowCare",
        "title": "GlowCare Vitamin C Serum",
        "description": (
            "Facial serum formulated with vitamin C and botanical extracts. "
            "Lightweight texture designed for a bright-looking complexion "
            "and daily skincare routines."
        ),
        "price_usd": 22.99,
        "average_rating": 4.3,
        "num_reviews": 203,
        "review_snippets": (
            "Easy to apply | "
            "Skin looks brighter | "
            "Bottle is small but lasts a while"
        ),
    },

    {
        "product_id": "P015",
        "category": "beauty",
        "brand": "SilkTouch",
        "title": "SilkTouch Hand Cream",
        "description": (
            "Rich hand cream with shea butter, glycerin, and botanical oils. "
            "Designed for dry hands and frequent daily use. Non-greasy finish."
        ),
        "price_usd": 11.99,
        "average_rating": 4.5,
        "num_reviews": 176,
        "review_snippets": (
            "Helps very dry hands | "
            "Not greasy | "
            "Pleasant texture"
        ),
    },


    # ---------------- SPORTS ----------------

    {
        "product_id": "P016",
        "category": "sports",
        "brand": "FlexFit",
        "title": "FlexFit Resistance Band Set",
        "description": (
            "Set of five resistance bands with different resistance levels "
            "and handles. Designed for home workouts, strength training, "
            "stretching, and rehabilitation exercises."
        ),
        "price_usd": 29.99,
        "average_rating": 4.5,
        "num_reviews": 341,
        "review_snippets": (
            "Good range of resistance | "
            "Handles feel sturdy | "
            "Useful for home workouts"
        ),
    },

    {
        "product_id": "P017",
        "category": "sports",
        "brand": "HydraGo",
        "title": "HydraGo Insulated Sports Bottle",
        "description": (
            "Insulated stainless steel sports bottle that keeps drinks "
            "cold for extended periods. Leak-resistant lid, carry loop, "
            "and 750 ml capacity."
        ),
        "price_usd": 24.99,
        "average_rating": 4.4,
        "num_reviews": 218,
        "review_snippets": (
            "Keeps water cold for hours | "
            "Lid does not leak | "
            "Easy to carry"
        ),
    },

    {
        "product_id": "P018",
        "category": "sports",
        "brand": "RunTrack",
        "title": "RunTrack Lightweight Running Belt",
        "description": (
            "Lightweight running belt with zippered pocket, adjustable "
            "strap, and reflective detail. Designed to carry a phone, "
            "keys, and small essentials during runs."
        ),
        "price_usd": 19.99,
        "average_rating": 4.2,
        "num_reviews": 131,
        "review_snippets": (
            "Barely noticeable while running | "
            "Fits my phone | "
            "Reflective strip is helpful at night"
        ),
    },


    # ---------------- KITCHEN ----------------

    {
        "product_id": "P019",
        "category": "kitchen",
        "brand": "ChefMate",
        "title": "ChefMate Nonstick Frying Pan",
        "description": (
            "Nonstick frying pan with aluminum body, comfortable "
            "heat-resistant handle, and even-heating surface. Suitable "
            "for eggs, vegetables, and everyday cooking."
        ),
        "price_usd": 31.99,
        "average_rating": 4.3,
        "num_reviews": 245,
        "review_snippets": (
            "Food releases easily | "
            "Heats evenly | "
            "Handle stays comfortable"
        ),
    },

    {
        "product_id": "P020",
        "category": "kitchen",
        "brand": "BrewPro",
        "title": "BrewPro Electric Coffee Grinder",
        "description": (
            "Compact electric coffee grinder with stainless steel blades, "
            "one-touch operation, and adjustable grinding time. Suitable "
            "for coffee beans and spices."
        ),
        "price_usd": 26.99,
        "average_rating": 4.2,
        "num_reviews": 167,
        "review_snippets": (
            "Easy one-touch operation | "
            "Grinds coffee quickly | "
            "A little noisy"
        ),
    },

    {
        "product_id": "P021",
        "category": "kitchen",
        "brand": "FreshBox",
        "title": "FreshBox Glass Food Container Set",
        "description": (
            "Set of reusable glass food containers with snap-lock lids. "
            "Microwave and dishwasher safe. Designed for meal prep, "
            "food storage, and leftovers."
        ),
        "price_usd": 36.99,
        "average_rating": 4.6,
        "num_reviews": 312,
        "review_snippets": (
            "Lids seal well | "
            "Glass feels durable | "
            "Great for meal prep"
        ),
    },


    # ---------------- OUTDOOR ----------------

    {
        "product_id": "P022",
        "category": "outdoor",
        "brand": "CampLite",
        "title": "CampLite Compact Camping Lantern",
        "description": (
            "Rechargeable LED camping lantern with multiple brightness "
            "modes, compact handle, and long-lasting battery. Designed "
            "for camping, emergency lighting, and outdoor use."
        ),
        "price_usd": 28.99,
        "average_rating": 4.4,
        "num_reviews": 188,
        "review_snippets": (
            "Bright enough for a tent | "
            "Battery lasts a long time | "
            "Compact for camping"
        ),
    },

    {
        "product_id": "P023",
        "category": "outdoor",
        "brand": "RainPeak",
        "title": "RainPeak Packable Waterproof Jacket",
        "description": (
            "Packable waterproof outdoor jacket with sealed seams, "
            "lightweight fabric, adjustable hood, and zippered pockets. "
            "Designed for hiking and rainy outdoor conditions."
        ),
        "price_usd": 69.99,
        "average_rating": 4.5,
        "num_reviews": 224,
        "review_snippets": (
            "Keeps rain out well | "
            "Packs into a small bag | "
            "Hood is adjustable"
        ),
    },

    {
        "product_id": "P024",
        "category": "outdoor",
        "brand": "TrailCamp",
        "title": "TrailCamp Insulated Hiking Mug",
        "description": (
            "Insulated stainless steel travel mug with secure lid and "
            "comfortable grip. Designed for hiking, camping, commuting, "
            "and keeping drinks warm."
        ),
        "price_usd": 21.99,
        "average_rating": 4.3,
        "num_reviews": 145,
        "review_snippets": (
            "Keeps coffee warm | "
            "Lid is secure | "
            "Good size for hiking"
        ),
    },


    # ---------------- TOYS ----------------

    {
        "product_id": "P025",
        "category": "toys",
        "brand": "BuildBuddy",
        "title": "BuildBuddy Magnetic Building Blocks",
        "description": (
            "Colorful magnetic building blocks for creative construction "
            "and imaginative play. Includes multiple shapes and pieces "
            "and is designed for children ages 5 and up."
        ),
        "price_usd": 29.99,
        "average_rating": 4.7,
        "num_reviews": 389,
        "review_snippets": (
            "Kids enjoy building different shapes | "
            "Magnets hold well | "
            "Good variety of pieces"
        ),
    },
]


# ==========================================
# 3. Create DataFrame
# ==========================================

df = pd.DataFrame(products)


# ==========================================
# 4. Save CSV
# ==========================================

df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8"
)


# ==========================================
# 5. Verification
# ==========================================

print("\n========================================")
print("Dataset created successfully!")
print("========================================")
print(f"File: {OUTPUT_FILE}")
print(f"Products: {len(df)}")
print(f"Columns: {len(df.columns)}")

print("\nCategories:")
print(df["category"].value_counts())

print("\nColumns:")
print(list(df.columns))

print("\nFirst 5 products:")
print(df[["product_id", "category", "brand", "title"]].head())

print("\n========================================")