
import pandas as pd
from src.retriever import retrieve_products


# Load dataset
df = pd.read_csv("data/amazon_dataset_curated.csv")


def get_product_text(row):
    return (
        str(row["title"]) + " "
        + str(row["description"]) + " "
        + str(row["review_snippets"])
    ).lower()


def has_attribute(row, attribute):
    text = get_product_text(row)

    if attribute == "waterproof":
        negative_phrases = [
            "not waterproof",
            "not specifically waterproof",
            "feet get wet quickly",
            "not suitable for rainy weather",
            "soaked in light rain",
            "gets soaked",
            "got soaked",
        ]

        if any(phrase in text for phrase in negative_phrases):
            return False

        return "waterproof" in text

    if attribute == "lightweight":
        return "lightweight" in text

    if attribute == "durable":
        durability_words = [
            "durable",
            "durability",
            "long lasting",
            "long-lasting",
            "sturdy",
            "won't fall apart",
            "doesn't fall apart",
        ]

        return any(word in text for word in durability_words)

    return False


def check_review_conflict(row, requirements):
    # Check only actual review snippets
    review_text = str(row["review_snippets"]).lower()

    if requirements["attributes"].get("waterproof"):
        negative_phrases = [
            "feet get wet quickly",
            "not suitable for rainy weather",
            "not waterproof",
            "not specifically waterproof",
            "soaked in light rain",
            "gets soaked",
            "got soaked",
        ]

        if any(
            phrase in review_text
            for phrase in negative_phrases
        ):
            return (
                "Review feedback suggests this product "
                "may not perform well in rain."
            )

    return ""


def matches_product_type(row, product_type):
    title = str(row["title"]).lower()
    category = str(row["category"]).lower()

    if product_type == "running":
        return (
            category == "footwear"
            and (
                "running" in title
                or "runner" in title
            )
            and (
                "shoe" in title
                or "runner" in title
                or "sneaker" in title
            )
        )

    if product_type == "sneaker":
        return (
            category == "footwear"
            and (
                "sneaker" in title
                or "shoe" in title
            )
        )

    if product_type == "footwear":
        return category == "footwear"

    return True


def filter_by_query_type(results, query):
    query_lower = query.lower()

    # -----------------------------------------
    # Wireless earbuds query
    # -----------------------------------------

    earbuds_query = (
        "earbuds" in query_lower
        or "earbud" in query_lower
        or "earphones" in query_lower
        or "wireless earbuds" in query_lower
        or "wireless earphones" in query_lower
    )

    if earbuds_query:
        title_lower = (
            results["title"]
            .astype(str)
            .str.lower()
        )

        category_lower = (
            results["category"]
            .astype(str)
            .str.lower()
        )

        return results[
            (category_lower == "electronics")
            &
            (
                title_lower.str.contains(
                    "earbuds",
                    regex=False
                )
            )
        ].copy()

    # -----------------------------------------
    # Running shoe query
    # -----------------------------------------

    running_query = (
        "running shoe" in query_lower
        or "running shoes" in query_lower
        or "running sneaker" in query_lower
        or "running sneakers" in query_lower
    )

    if running_query:
        title_lower = (
            results["title"]
            .astype(str)
            .str.lower()
        )

        return results[
            (
                results["category"]
                .astype(str)
                .str.lower()
                == "footwear"
            )
            &
            (
                title_lower.str.contains(
                    "running",
                    regex=False
                )
                |
                title_lower.str.contains(
                    "runner",
                    regex=False
                )
            )
            &
            (
                title_lower.str.contains(
                    "shoe",
                    regex=False
                )
                |
                title_lower.str.contains(
                    "runner",
                    regex=False
                )
                |
                title_lower.str.contains(
                    "sneaker",
                    regex=False
                )
            )
        ].copy()

        return filtered

    # -----------------------------------------
    # Sneaker query
    # -----------------------------------------

    sneaker_query = (
        "sneaker" in query_lower
        or "sneakers" in query_lower
    )

    if sneaker_query:
        title_lower = (
            results["title"]
            .astype(str)
            .str.lower()
        )

        return results[
            (
                results["category"]
                .astype(str)
                .str.lower()
                == "footwear"
            )
            &
            (
                title_lower.str.contains(
                    "sneaker",
                    regex=False
                )
                |
                title_lower.str.contains(
                    "shoe",
                    regex=False
                )
            )
        ].copy()

    # -----------------------------------------
    # Shoe query
    # -----------------------------------------

    shoe_query = (
        "shoe" in query_lower
        or "shoes" in query_lower
    )

    if shoe_query:
        title_lower = (
            results["title"]
            .astype(str)
            .str.lower()
        )

        return results[
            (
                results["category"]
                .astype(str)
                .str.lower()
                == "footwear"
            )
            &
            (
                title_lower.str.contains(
                    "shoe",
                    regex=False
                )
                |
                title_lower.str.contains(
                    "runner",
                    regex=False
                )
                |
                title_lower.str.contains(
                    "sneaker",
                    regex=False
                )
            )
        ].copy()

    return results


def rank_products(query, top_k=5):

    # Process query
    requirements = __import__(
        "src.query_processor",
        fromlist=["process_query"]
    ).process_query(query)

    # -----------------------------------------
    # Review-specific product filtering
    # -----------------------------------------

    review_query = requirements.get(
        "review_query",
        False
    )

    product_name = requirements.get(
        "product_name"
    )

    if review_query and product_name:

        product_name_lower = product_name.lower()

        title_matches = df[
            df["title"]
            .astype(str)
            .str.lower()
            .str.contains(
                product_name_lower,
                regex=False
            )
        ].copy()

        if not title_matches.empty:

            results = title_matches.copy()

            results["final_score"] = 100.0
            results["review_warning"] = ""

            for index, row in results.iterrows():

                warning = check_review_conflict(
                    row,
                    requirements
                )

                results.loc[
                    index,
                    "review_warning"
                ] = warning

            return results.head(top_k)

    # -----------------------------------------
    # Normal retrieval
    # -----------------------------------------

    candidates = retrieve_products(
        query,
        top_k=None
    )

    results = df[
        df["product_id"].isin(
            candidates["product_id"]
        )
    ].copy()

    # Apply product-type filter
    results = filter_by_query_type(
        results,
        query
    )

    if results.empty:
        return results

    query_lower = query.lower()

    # -----------------------------------------
    # Query types
    # -----------------------------------------

    wants_running = (
        "running shoe" in query_lower
        or "running shoes" in query_lower
        or "running sneaker" in query_lower
        or "running sneakers" in query_lower
    )

    wants_rain = (
        "rain" in query_lower
        or "rainy" in query_lower
        or "wet" in query_lower
        or "waterproof" in query_lower
    )

    wants_earbuds = (
        "earbuds" in query_lower
        or "earbud" in query_lower
        or "earphones" in query_lower
    )

    results["final_score"] = 0.0
    results["review_warning"] = ""

    budget = requirements.get("budget")
    has_explicit_budget = budget is not None

    # -----------------------------------------
    # Score each product
    # -----------------------------------------

    for index, row in results.iterrows():

        score = 0.0

        title = str(row["title"]).lower()
        category = str(row["category"]).lower()
        text = get_product_text(row)

        product_type = requirements.get(
            "product_type"
        )

        # Product type
        if product_type:

            if matches_product_type(
                row,
                product_type
            ):
                score += 10.0
            else:
                score -= 15.0

        # Running
        if wants_running:

            if (
                category == "footwear"
                and (
                    "running" in title
                    or "runner" in title
                )
            ):
                score += 12.0
            else:
                score -= 20.0

        # Earbuds
        if wants_earbuds:

            if (
                category == "electronics"
                and "earbuds" in title
            ):
                score += 15.0
            else:
                score -= 20.0

        # Required attributes
        for attribute, required in requirements[
            "attributes"
        ].items():

            if not required:
                continue

            if attribute in [
                "casual",
                "sneaker"
            ]:
                continue

            if has_attribute(
                row,
                attribute
            ):
                score += 3.0
            else:
                score -= 4.0

        # Casual
        if requirements["attributes"].get(
            "casual"
        ):

            if "casual" in text:
                score += 3.0
            else:
                score -= 2.0

        # Durable
        if requirements["attributes"].get(
            "durable"
        ):

            if has_attribute(
                row,
                "durable"
            ):
                score += 3.0
            else:
                score -= 2.0

        # Waterproof
        if requirements["attributes"].get(
            "waterproof"
        ):

            if has_attribute(
                row,
                "waterproof"
            ):
                score += 5.0
            else:
                score -= 6.0

        # Use case
        for use in requirements["uses"]:

            if use.lower() in text:
                score += 2.0
            else:
                score -= 1.0

        # Rain / wet use
        if wants_rain:

            negative_rain_phrases = [
                "soaked in light rain",
                "gets soaked",
                "got soaked",
                "feet get wet quickly",
                "not suitable for rainy weather",
                "not waterproof",
                "not specifically waterproof",
            ]

            review_text = str(
                row["review_snippets"]
            ).lower()

            rain_problem = any(
                phrase in review_text
                for phrase in negative_rain_phrases
            )

            if rain_problem:

                score -= 8.0

                results.loc[
                    index,
                    "review_warning"
                ] = (
                    "Review feedback suggests this product "
                    "may not perform well in rain."
                )

        # Budget
        price = float(
            row["price_usd"]
        )

        if has_explicit_budget:

            if price <= budget:
                score += 8.0

            else:

                difference = (
                    price - budget
                )

                if difference <= 10:
                    score -= 8.0

                elif difference <= 25:
                    score -= 12.0

                else:
                    score -= 18.0

        # Rating
        rating = float(
            row["average_rating"]
        )

        score += rating / 20.0

        results.loc[
            index,
            "final_score"
        ] = score

    # -----------------------------------------
    # Budget priority
    # -----------------------------------------

    if has_explicit_budget:

        results["within_budget"] = (
            results["price_usd"] <= budget
        )

        results = results.sort_values(
            by=[
                "within_budget",
                "final_score",
                "average_rating"
            ],
            ascending=[
                False,
                False,
                False
            ]
        )

    else:

        results = results.sort_values(
            by=[
                "final_score",
                "average_rating"
            ],
            ascending=[
                False,
                False
            ]
        )

    return results.head(top_k)


def recommend_products(query, top_k=5):

    requirements = __import__(
        "src.query_processor",
        fromlist=["process_query"]
    ).process_query(query)

    # -----------------------------------------
    # REVIEW-ONLY QUERY
    # -----------------------------------------

    if (
        requirements.get("review_query")
        and requirements.get("product_name")
    ):

        product_name = (
            requirements["product_name"]
            .lower()
        )

        matching_products = df[
            df["title"]
            .astype(str)
            .str.lower()
            .str.contains(
                product_name,
                regex=False
            )
        ].copy()

        print("\nReview Results:\n")

        if matching_products.empty:

            print(
                f"No product found matching "
                f"'{requirements['product_name']}'."
            )

            return matching_products

        for _, product in matching_products.head(
            top_k
        ).iterrows():

            print(
                f"Product: {product['title']}"
            )

            print("Review evidence:")

            review_text = str(
                product["review_snippets"]
            )

            reviews = [
                review.strip()
                for review in review_text.split("|")
                if review.strip()
            ]

            if not reviews:
                reviews = [
                    review_text.strip()
                ]

            for review in reviews:
                print(f"- {review}")

            if requirements[
                "attributes"
            ].get("waterproof"):

                text = review_text.lower()

                negative_rain_phrases = [
                    "feet get wet quickly",
                    "not specifically waterproof",
                    "not waterproof",
                    "not suitable for rainy weather",
                    "soaked in light rain",
                    "gets soaked",
                    "got soaked",
                ]

                rain_problem = any(
                    phrase in text
                    for phrase in negative_rain_phrases
                )

                if rain_problem:

                    print(
                        "\nRain takeaway: "
                        "The reviews indicate that this "
                        "product may not be suitable "
                        "for rainy conditions."
                    )

            print()

        return matching_products.head(
            top_k
        )

    # -----------------------------------------
    # NORMAL RECOMMENDATION
    # -----------------------------------------

    results = rank_products(
        query,
        top_k=top_k
    )

    print("\nRecommended Products:\n")

    if results.empty:

        print(
            "No closely matching products found."
        )

        return results

    budget = requirements.get(
        "budget"
    )

    # -----------------------------------------
    # Budget query
    # -----------------------------------------

    if budget is not None:

        within_budget = results[
            results["price_usd"] <= budget
        ].copy()

        over_budget = results[
            results["price_usd"] > budget
        ].copy()

        if not within_budget.empty:

            print("Best Match:")

            best = within_budget.iloc[0]

            price = float(
                best["price_usd"]
            )

            rating = float(
                best["average_rating"]
            )

            remaining = (
                budget - price
            )

            print(
                f"\n{best['title']}"
            )

            print(
                f"Price: ${price:.2f}"
            )

            print(
                f"Rating: {rating:.1f}"
            )

            print(
                f"Within your ${budget:.2f} "
                f"budget by ${remaining:.2f}."
            )

            if best["review_warning"]:

                print(
                    "Warning: "
                    + best["review_warning"]
                )

            if len(within_budget) > 1:

                print(
                    "\nOther Matches:"
                )

                for _, product in within_budget.iloc[
                    1:
                ].iterrows():

                    price = float(
                        product["price_usd"]
                    )

                    rating = float(
                        product["average_rating"]
                    )

                    remaining = (
                        budget - price
                    )

                    print(
                        f"\n{product['title']}"
                    )

                    print(
                        f"Price: ${price:.2f}"
                    )

                    print(
                        f"Rating: {rating:.1f}"
                    )

                    print(
                        f"Within budget by "
                        f"${remaining:.2f}."
                    )

        if not over_budget.empty:

            print(
                "\nBetter Options:"
            )

            shown = 0

            for _, product in over_budget.iterrows():

                price = float(
                    product["price_usd"]
                )

                rating = float(
                    product["average_rating"]
                )

                over_amount = (
                    price - budget
                )

                if over_amount <= 25:

                    print(
                        f"\n{product['title']}"
                    )

                    print(
                        f"Price: ${price:.2f}"
                    )

                    print(
                        f"Rating: {rating:.1f}"
                    )

                    print(
                        f"${over_amount:.2f} over your "
                        f"${budget:.2f} budget, "
                        f"but this is a strong "
                        f"matching option."
                    )

                    if product[
                        "review_warning"
                    ]:

                        print(
                            "Warning: "
                            + product[
                                "review_warning"
                            ]
                        )

                    shown += 1

            if shown == 0:

                print(
                    "No close over-budget "
                    "alternatives found."
                )

    # -----------------------------------------
    # No budget
    # -----------------------------------------

    else:

        for _, product in results.iterrows():

            print(
                f"\n{product['title']}"
            )

            print(
                f"Price: "
                f"${float(product['price_usd']):.2f}"
            )

            print(
                f"Rating: "
                f"{product['average_rating']}"
            )

            if product[
                "review_warning"
            ]:

                print(
                    "Warning: "
                    + product[
                        "review_warning"
                    ]
                )

    # -----------------------------------------
    # SONICPULSE UPSELL
    # -----------------------------------------

    query_lower = query.lower()

    earbuds_query = (
        "earbuds" in query_lower
        or "earbud" in query_lower
        or "earphones" in query_lower
    )

    if earbuds_query:

        lite = df[
            df["title"]
            .astype(str)
            .str.lower()
            .str.contains(
                "sonicpulse lite",
                regex=False
            )
        ]

        pro = df[
            df["title"]
            .astype(str)
            .str.lower()
            .str.contains(
                "sonicpulse pro",
                regex=False
            )
        ]

        if (
            not lite.empty
            and not pro.empty
        ):

            lite_price = float(
                lite.iloc[0]["price_usd"]
            )

            pro_price = float(
                pro.iloc[0]["price_usd"]
            )

            extra_price = (
                pro_price - lite_price
            )

            print(
                "\nOptional Upgrade:"
            )

            print(
                f"{pro.iloc[0]['title']}"
            )

            print(
                f"Upgrade for "
                f"${extra_price:.2f} more."
            )

            print(
                "Why: The Pro model adds active "
                "noise cancellation, transparency "
                "mode, and up to 30 hours of "
                "battery life."
            )

    return results
