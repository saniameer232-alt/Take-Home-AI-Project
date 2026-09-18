import json
import pandas as pd

from src.ranker import has_attribute, df


product_ids = [
    "P001",
    "P002",
    "P023"
]


attribute_results = []


for product_id in product_ids:

    product = df[
        df["product_id"] == product_id
    ].iloc[0]

    text = (
        str(product["description"])
        + " "
        + str(product["review_snippets"])
    ).lower()

    attributes = {
        "waterproof": has_attribute(
            product,
            "waterproof"
        ),

        "lightweight": has_attribute(
            product,
            "lightweight"
        ),

        "running": "running" in text,

        "outdoor_use": (
            "outdoor" in text
            or "hiking" in text
            or "trail" in text
        )
    }


    product_json = {
        "product_id": product["product_id"],
        "title": product["title"],
        "category": product["category"],
        "price_usd": float(product["price_usd"]),
        "average_rating": float(product["average_rating"]),
        "attributes": attributes
    }


    attribute_results.append(product_json)


print("\nAttribute Extraction JSON:\n")

print(
    json.dumps(
        attribute_results,
        indent=4
    )
)