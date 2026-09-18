from src.ranker import rank_products


query = "I want a casual sneaker that won't fall apart in light rain."


results = rank_products(
    query,
    top_k=5
)


print("\nReview Scenario Test:\n")

print(
    results[
        [
            "product_id",
            "title",
            "price_usd",
            "average_rating",
            "final_score",
            "review_warning"
        ]
    ].to_string(index=False)
)