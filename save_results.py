
import pandas as pd

from src.ranker import rank_products
from src.query_processor import process_query


# -----------------------------------------
# TEST QUERIES
# -----------------------------------------

queries = [
    "I need a lightweight waterproof running shoe under $80",
    "I need something for running",
    "I need something good for outdoor activities",
    "I need a running shoe and people say it gets wet in rain",
    "I need a running shoe under $70",
    "I need wireless earbuds",
    "I need wireless earbuds for better sound quality"
]


# -----------------------------------------
# SAVE RESULTS
# -----------------------------------------

results = []


for query in queries:

    requirements = process_query(query)

    # Ambiguous query
    if requirements["needs_clarification"]:

        results.append({
            "Query": query,
            "Result": "Clarification required",
            "Price": "",
            "Rating": "",
            "Reason": "Product type is unclear"
        })

        continue

    # Rank products
    ranked = rank_products(
        query,
        top_k=5
    )

    if ranked.empty:

        results.append({
            "Query": query,
            "Result": "No suitable product found",
            "Price": "",
            "Rating": "",
            "Reason": ""
        })

        continue

    # Best recommendation
    best = ranked.iloc[0]

    # Build reason
    reasons = []

    if requirements["uses"]:
        reasons.append(
            "matches " +
            ", ".join(requirements["uses"])
        )

    if requirements["attributes"].get("lightweight"):
        reasons.append("lightweight")

    if requirements["attributes"].get("waterproof"):
        reasons.append("waterproof")

    if requirements["budget"] is not None:

        if float(best["price_usd"]) <= requirements["budget"]:
            reasons.append("within budget")
        else:
            reasons.append("better attribute match despite budget")

    if not reasons:
        reasons.append("best ranked match")

    results.append({
        "Query": query,
        "Result": best["title"],
        "Price": f"${float(best['price_usd']):.2f}",
        "Rating": float(best["average_rating"]),
        "Reason": ", ".join(reasons)
    })


# -----------------------------------------
# CREATE DATAFRAME
# -----------------------------------------

results_df = pd.DataFrame(results)


# -----------------------------------------
# SAVE CSV
# -----------------------------------------

output_file = "recommendation_results.csv"

results_df.to_csv(
    output_file,
    index=False
)


# -----------------------------------------
# DISPLAY RESULTS
# -----------------------------------------

print("\nRecommendation Results:\n")

print(
    results_df.to_string(
        index=False
    )
)

print(
    f"\nResults saved to: {output_file}"
)

