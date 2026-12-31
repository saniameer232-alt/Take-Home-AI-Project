
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.query_processor import process_query
from src.ranker import rank_products, df


app = FastAPI(
    title="Conversational Product Recommendation API",
    description="AI-powered product search and recommendation backend",
    version="1.0.0"
)


class RecommendationRequest(BaseModel):
    query: str = Field(min_length=1, max_length=1000)
    top_k: int = Field(default=5, ge=1, le=20)


@app.get("/")
def home():
    return {
        "message": "Product Recommendation API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "dataset_products": len(df)
    }


@app.post("/recommend")
def recommend(request: RecommendationRequest):

    query = request.query.strip()

    if not query:
        raise HTTPException(
            status_code=400,
            detail="Query cannot be empty."
        )

    try:
        requirements = process_query(query)

        if requirements["needs_clarification"]:
            return {
                "status": "clarification_required",
                "message": "What type of product are you looking for?",
                "examples": [
                    "Running shoes",
                    "Wireless earbuds",
                    "Outdoor products",
                    "Another product"
                ]
            }

        ranked = rank_products(
            query,
            top_k=request.top_k
        )

        if ranked.empty:
            return {
                "status": "no_results",
                "message": "Sorry, no suitable products were found.",
                "products": []
            }

        def product_details(product):

            details = {
                "product_id": str(product["product_id"]),
                "title": str(product["title"]),
                "price_usd": float(product["price_usd"]),
                "average_rating": float(product["average_rating"]),
                "final_score": float(product["final_score"]),
                "review_warning": (
                    str(product["review_warning"])
                    if pd.notna(product.get("review_warning"))
                    else ""
                )
            }

            # Include actual customer reviews for review queries
            if requirements.get("review_query"):

                review_text = str(
                    product.get("review_snippets", "")
                )

                if review_text.lower() == "nan":
                    review_text = ""

                details["reviews"] = [
                    review.strip()
                    for review in review_text.split("|")
                    if review.strip()
                ]

            return details

        def waterproof_message(product):

            if not requirements["attributes"].get("waterproof"):
                return ""

            product_row = df[
                df["product_id"] == product["product_id"]
            ]

            if product_row.empty:
                return "Waterproof capability could not be verified."

            row = product_row.iloc[0]

            text = (
                str(row["description"])
                + " "
                + str(row["review_snippets"])
            ).lower()

            negative_phrases = [
                "not waterproof",
                "not specifically waterproof",
                "feet get wet quickly",
                "not suitable for rainy weather"
            ]

            if any(phrase in text for phrase in negative_phrases):
                return (
                    "This product may not be suitable for rain."
                )

            if "waterproof" in text:
                return "It matches the waterproof requirement."

            return (
                "Waterproof capability is not clearly mentioned."
            )

        best = ranked.iloc[0]
        best_details = product_details(best)

        best_details["waterproof_message"] = waterproof_message(best)

        messages = []

        if requirements["uses"]:
            messages.append(
                "It matches your "
                + ", ".join(requirements["uses"])
                + " requirement."
            )

        if requirements["attributes"].get("lightweight"):
            messages.append(
                "It matches the lightweight requirement."
            )

        if best_details["waterproof_message"]:
            messages.append(best_details["waterproof_message"])

        budget = requirements["budget"]

        if budget is not None:
            price = best_details["price_usd"]

            if price <= budget:
                messages.append("Within your budget.")
            else:
                messages.append(
                    f"This product is ${price - budget:.2f} over your budget."
                )
                messages.append(
                    "Trade-off: It better matches your requested attributes."
                )

        other_options = []

        for _, product in ranked.iloc[1:].iterrows():

            details = product_details(product)

            details["waterproof_message"] = waterproof_message(product)

            other_options.append(details)

        earbuds_query = any(
            word in query.lower()
            for word in ["earbuds", "earbud", "earphones"]
        )

        optional_upgrade = None

        if earbuds_query:

            lite = df[
                df["title"].astype(str).str.lower().str.contains(
                    "sonicpulse lite",
                    regex=False
                )
            ]

            pro = df[
                df["title"].astype(str).str.lower().str.contains(
                    "sonicpulse pro",
                    regex=False
                )
            ]

            if not lite.empty and not pro.empty:

                lite_price = float(lite.iloc[0]["price_usd"])
                pro_price = float(pro.iloc[0]["price_usd"])

                optional_upgrade = {
                    "title": str(pro.iloc[0]["title"]),
                    "additional_price_usd": round(
                        pro_price - lite_price, 2
                    ),
                    "benefits": [
                        "Active noise cancellation",
                        "Transparency mode",
                        "Up to 30 hours of battery life"
                    ]
                }

        return {
            "status": "success",
            "query": query,
            "requirements": requirements,
            "best_match": best_details,
            "messages": messages,
            "other_options": other_options,
            "optional_upgrade": optional_upgrade
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
