
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load products
df = pd.read_csv("data/amazon_dataset_curated.csv")


# Product information combine karein
df["text"] = (
    df["title"].fillna("") + " "
    + df["description"].fillna("") + " "
    + df["review_snippets"].fillna("")
).str.lower()


# TF-IDF
vectorizer = TfidfVectorizer(
    lowercase=True,
    ngram_range=(1, 2)
)

product_vectors = vectorizer.fit_transform(df["text"])


def retrieve_products(query, top_k=None):

    query_lower = query.lower()

    # User query ko TF-IDF vector mein convert karein
    query_vector = vectorizer.transform([query_lower])

    # Similarity calculate karein
    scores = cosine_similarity(
        query_vector,
        product_vectors
    )[0]

    # Copy banayein
    results = df.copy()

    results["score"] = scores

    # Running shoe queries ke liye related words ko consider karein
    if "running shoe" in query_lower or "running shoes" in query_lower:

        for index, row in results.iterrows():

            title = str(row["title"]).lower()

            # Running-related product
            if "running" in title or "runner" in title:
                results.loc[index, "score"] += 0.20

            # Shoe-related product
            if "shoe" in title or "runner" in title:
                results.loc[index, "score"] += 0.10

    # Agar top_k nahi diya gaya to tamam products return karein
    if top_k is None:
        top_k = len(results)

    results = results.sort_values(
        "score",
        ascending=False
    ).head(top_k)

    return results[
        [
            "product_id",
            "title",
            "price_usd",
            "average_rating",
            "score"
        ]
    ]

