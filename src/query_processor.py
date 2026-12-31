
import re


def process_query(query):
    original_query = query
    query = query.lower().strip()

    # -------------------------
    # Budget extraction
    # -------------------------
    budget = None

    budget_match = re.search(
        r"(?:under|below|less\s+than|within|upto|up\s+to)?\s*\$?\s*(\d+(?:\.\d+)?)",
        query
    )

    if budget_match:
        number = budget_match.group(1)

        has_budget_word = any(
            word in query
            for word in [
                "under",
                "below",
                "less than",
                "within",
                "upto",
                "up to"
            ]
        )

        has_dollar = "$" in query

        if has_budget_word or has_dollar:
            budget = float(number)

    # -------------------------
    # Attribute extraction
    # -------------------------
    attributes = {
        "waterproof": (
            "waterproof" in query
            or "rain" in query
            or "rainy" in query
            or "water resistant" in query
            or "water-resistant" in query
        ),

        "lightweight": "lightweight" in query,

        "durable": (
            "durable" in query
            or "durability" in query
            or "won't fall apart" in query
            or "will not fall apart" in query
            or "long lasting" in query
            or "long-lasting" in query
        ),

        "casual": "casual" in query,

        "sneaker": (
            "sneaker" in query
            or "sneakers" in query
        ),
    }

    # -------------------------
    # Use extraction
    # -------------------------
    uses = []

    for word in ["running", "walking", "camping", "hiking"]:
        if word in query:
            uses.append(word)

    # -------------------------
    # Product type
    # -------------------------
    product_type = None

    if "sneaker" in query or "sneakers" in query:
        product_type = "sneaker"

    elif "shoe" in query or "shoes" in query:
        product_type = "shoe"

    elif "blanket" in query:
        product_type = "blanket"

    # -------------------------
    # Review-only query
    # -------------------------
    review_query = (
        "review" in query
        or "reviews" in query
        or "what do people say" in query
        or "what do customers say" in query
        or "feedback" in query
    )

    # -------------------------
    # Product name extraction
    # -------------------------
    product_name = None

    if review_query and "about" in query:

        after_about = query.split("about", 1)[1].strip()

        # Remove common question endings and punctuation
        after_about = re.sub(
            r"[?.!,;:]+$",
            "",
            after_about
        ).strip()

        # Remove common words after product name
        product_name = re.split(
            r"\b(in|on|for|with|regarding|reviews?)\b",
            after_about,
            maxsplit=1
        )[0].strip()

        if product_name:
            product_name = product_name.title()

    # -------------------------
    # Clarification
    # -------------------------
    vague_words = [
        "something",
        "anything",
        "nice"
    ]

    needs_clarification = any(
        word in query
        for word in vague_words
    )

    return {
        "query": original_query,
        "budget": budget,
        "attributes": attributes,
        "uses": uses,
        "product_type": product_type,
        "product_name": product_name,
        "review_query": review_query,
        "needs_clarification": needs_clarification
    }
