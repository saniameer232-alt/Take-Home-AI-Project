
import pandas as pd
import streamlit as st

from src.query_processor import process_query
from src.ranker import rank_products, df


st.set_page_config(
    page_title="Product Recommendation Assistant",
    page_icon="🛍️"
)

st.title("🛍️ Product Recommendation Assistant")


query = st.chat_input("What product are you looking for?")


if query:
    st.chat_message("user").write(query)

    with st.chat_message("assistant"):

        requirements = process_query(query)

        # -----------------------------------
        # Clarification
        # -----------------------------------

        if requirements["needs_clarification"]:

            st.write("What type of product are you looking for?")

            st.write(
                "For example: running shoes, "
                "wireless earbuds, outdoor products, "
                "or another product."
            )

        else:

            ranked = rank_products(query, top_k=5)

            # -----------------------------------
            # No results
            # -----------------------------------

            if ranked.empty:

                st.warning(
                    "Sorry, no suitable products were found."
                )

            else:

                # -----------------------------------
                # Best Match
                # -----------------------------------

                best = ranked.iloc[0]

                st.write("### 🥇 Best Match")

                st.write(
                    f"**{best['title']}**"
                )

                st.write(
                    f"Price: ${float(best['price_usd']):.2f}"
                )

                st.write(
                    f"Rating: "
                    f"{float(best['average_rating']):.1f} / 5"
                )

                # -----------------------------------
                # Uses
                # -----------------------------------

                if requirements["uses"]:

                    st.write(
                        "It matches your "
                        + ", ".join(requirements["uses"])
                        + " requirement."
                    )

                # -----------------------------------
                # Lightweight
                # -----------------------------------

                if requirements["attributes"].get("lightweight"):

                    st.write(
                        "It matches the lightweight requirement."
                    )

                # -----------------------------------
                # Waterproof / Rain
                # -----------------------------------

                if requirements["attributes"].get("waterproof"):

                    product_row = df[
                        df["product_id"] == best["product_id"]
                    ].iloc[0]

                    product_text = (
                        str(product_row["description"])
                        + " "
                        + str(product_row["review_snippets"])
                    ).lower()

                    if (
                        "not waterproof" in product_text
                        or "not specifically waterproof" in product_text
                        or "feet get wet quickly" in product_text
                        or "not suitable for rainy weather" in product_text
                    ):

                        st.warning(
                            "⚠️ This product has information suggesting "
                            "it may not be suitable for rain."
                        )

                    elif "waterproof" in product_text:

                        st.write(
                            "It matches the waterproof requirement."
                        )

                    else:

                        st.warning(
                            "⚠️ This product does not clearly meet "
                            "the waterproof requirement."
                        )

                # -----------------------------------
                # Budget
                # -----------------------------------

                if requirements["budget"] is not None:

                    budget = requirements["budget"]
                    price = float(best["price_usd"])

                    if price <= budget:

                        st.success(
                            "✅ Within your budget."
                        )

                    else:

                        difference = price - budget

                        st.warning(
                            f"⚠️ This product is "
                            f"${difference:.2f} over your budget."
                        )

                        st.write(
                            "Trade-off: It better matches "
                            "your requested attributes."
                        )

                # -----------------------------------
                # Review Warning
                # -----------------------------------

                if (
                    "review_warning" in best.index
                    and pd.notna(best["review_warning"])
                    and str(best["review_warning"]).strip()
                ):

                    st.warning(
                        f"⚠️ Review warning: "
                        f"{best['review_warning']}"
                    )

                # -----------------------------------
                # Other Options
                # -----------------------------------

                other_options = ranked.iloc[1:].copy()

                if not other_options.empty:

                    st.write("### Other Options")

                    for _, product in other_options.iterrows():

                        st.write(
                            f"**{product['title']}**"
                        )

                        st.write(
                            f"Price: "
                            f"${float(product['price_usd']):.2f}"
                        )

                        st.write(
                            f"Rating: "
                            f"{float(product['average_rating']):.1f} / 5"
                        )

                        other_row = df[
                            df["product_id"]
                            == product["product_id"]
                        ].iloc[0]

                        # -----------------------------------
                        # Single Review Warning
                        # -----------------------------------

                        if (
                            "review_warning" in product.index
                            and pd.notna(product["review_warning"])
                            and str(product["review_warning"]).strip()
                        ):

                            st.warning(
                                f"⚠️ {product['review_warning']}"
                            )

                        # -----------------------------------
                        # Waterproof Warning
                        # -----------------------------------

                        elif requirements["attributes"].get(
                            "waterproof"
                        ):

                            other_text = (
                                str(other_row["description"])
                                + " "
                                + str(other_row["review_snippets"])
                            ).lower()

                            if (
                                "not waterproof" in other_text
                                or "not specifically waterproof"
                                in other_text
                                or "feet get wet quickly" in other_text
                                or "not suitable for rainy weather"
                                in other_text
                            ):

                                st.warning(
                                    "⚠️ This product may not be "
                                    "suitable for rainy conditions."
                                )

                            elif "waterproof" not in other_text:

                                st.warning(
                                    "⚠️ Waterproof capability is "
                                    "not clearly mentioned."
                                )

                # -----------------------------------
                # Earbuds Upsell
                # -----------------------------------

                earbuds_query = (
                    "earbuds" in query.lower()
                    or "earbud" in query.lower()
                    or "earphones" in query.lower()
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

                    if not lite.empty and not pro.empty:

                        lite_price = float(
                            lite.iloc[0]["price_usd"]
                        )

                        pro_price = float(
                            pro.iloc[0]["price_usd"]
                        )

                        extra_price = (
                            pro_price - lite_price
                        )

                        st.write("### 💡 Optional Upgrade")

                        st.write(
                            f"**{pro.iloc[0]['title']}**"
                        )

                        st.write(
                            f"Upgrade for "
                            f"**${extra_price:.2f} more**."
                        )

                        st.write(
                            "Why: The Pro model adds active "
                            "noise cancellation, transparency "
                            "mode, and up to 30 hours of "
                            "battery life."
                        )

