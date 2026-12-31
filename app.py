
import os
import requests
import streamlit as st


# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="Product Recommendation Assistant",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ Product Recommendation Assistant")
st.caption("AI-powered conversational product recommendations")


# -----------------------------------------
# BACKEND API CONNECTION
# -----------------------------------------

DEFAULT_API_URL = (
    "https://take-home-ai-project-ay54-c2jg77sbh-sania-mir.vercel.app"
)

BACKEND_API_URL = os.getenv("BACKEND_API_URL", DEFAULT_API_URL)

try:
    if "BACKEND_API_URL" in st.secrets:
        BACKEND_API_URL = st.secrets["BACKEND_API_URL"]
except Exception:
    pass

BACKEND_API_URL = BACKEND_API_URL.rstrip("/")


def get_recommendations(query, top_k=5):

    endpoint = f"{BACKEND_API_URL}/recommend"

    payload = {
        "query": query,
        "top_k": top_k
    }

    response = requests.post(
        endpoint,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    return response.json()


# -----------------------------------------
# GREETING DETECTION
# -----------------------------------------

def is_greeting(query):

    normalized_query = query.lower().strip()

    normalized_query = normalized_query.strip("!.,? ")

    greetings = {
        "hi",
        "hello",
        "hey",
        "hii",
        "hiii",
        "good morning",
        "good afternoon",
        "good evening",
        "how are you"
    }

    return normalized_query in greetings


# -----------------------------------------
# PRODUCT DISPLAY
# -----------------------------------------

def display_product(product, heading=None, requirements=None):

    if heading:
        st.markdown(f"### {heading}")

    st.markdown(f"**{product.get('title', 'Product')}**")

    price = product.get("price_usd")
    rating = product.get("average_rating")

    if price is not None:
        st.write(f"💰 Price: ${float(price):.2f}")

    if rating is not None:
        st.write(f"⭐ Rating: {float(rating):.1f} / 5")

    # Customer reviews
    reviews = product.get("reviews", [])

    if reviews:
        st.write("**Customer Reviews:**")

        for review in reviews:
            st.write(f"• {review}")

    # Waterproof information
    waterproof_message = product.get("waterproof_message")

    if waterproof_message:
        st.info(waterproof_message)

    if requirements:

        budget = requirements.get("budget")

        if budget is not None and price is not None:

            if float(price) <= float(budget):
                st.success("✅ Within your budget.")

            else:
                difference = float(price) - float(budget)

                st.warning(
                    f"⚠️ ${difference:.2f} over your budget."
                )


# -----------------------------------------
# CHAT INTERFACE
# -----------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User input
query = st.chat_input(
    "What product are you looking for?"
)


if query:

    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    with st.chat_message("user"):
        st.write(query)

    with st.chat_message("assistant"):

        # Handle greetings without calling the backend
        if is_greeting(query):

            answer = (
                "Hello! 👋 Welcome to the Product Recommendation Assistant.\n\n"
                "I can help you find products based on your needs, budget, "
                "and preferences.\n\n"
                "What product are you looking for today? "
                "For example: running shoes, wireless earbuds, "
                "or outdoor products."
            )

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        else:

            with st.spinner("Finding the best products..."):

                try:

                    # Call deployed FastAPI backend
                    data = get_recommendations(
                        query,
                        top_k=5
                    )

                    if data.get("status") != "success":

                        answer = data.get(
                            "message",
                            "Unable to get recommendations."
                        )

                        st.error(answer)

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer
                        })

                    else:

                        requirements = data.get(
                            "requirements",
                            {}
                        )

                        # Clarification
                        if requirements.get("needs_clarification"):

                            answer = (
                                "What type of product are you looking for?\n\n"
                                "For example: running shoes, wireless earbuds, "
                                "outdoor products, or another product."
                            )

                            st.write(answer)

                            st.session_state.messages.append({
                                "role": "assistant",
                                "content": answer
                            })

                        else:

                            best_match = data.get("best_match")

                            other_options = data.get(
                                "other_options",
                                []
                            )

                            if not best_match:

                                answer = (
                                    "Sorry, no suitable products were found. "
                                    "Please try another search."
                                )

                                st.warning(answer)

                                st.session_state.messages.append({
                                    "role": "assistant",
                                    "content": answer
                                })

                            else:

                                # Best Match
                                st.markdown("## 🥇 Best Match")

                                display_product(
                                    best_match,
                                    requirements=requirements
                                )

                                # Backend messages
                                backend_messages = data.get("messages", [])

                                for message in backend_messages:
                                    st.info(message)

                                # Other Options
                                if other_options:

                                    st.markdown("---")
                                    st.markdown("## Other Options")

                                    for product in other_options:

                                        with st.container():

                                            display_product(
                                                product,
                                                requirements=requirements
                                            )

                                            st.divider()

                                # Optional Upgrade
                                upgrade = data.get("optional_upgrade")

                                if upgrade:

                                    st.markdown("## 💡 Optional Upgrade")

                                    if isinstance(upgrade, dict):
                                        display_product(upgrade)
                                    else:
                                        st.write(upgrade)

                                # Save assistant response
                                assistant_text = (
                                    f"Best Match: "
                                    f"{best_match.get('title', 'Product')}"
                                )

                                st.session_state.messages.append({
                                    "role": "assistant",
                                    "content": assistant_text
                                })

                except requests.exceptions.Timeout:

                    answer = (
                        "The backend is taking too long to respond. "
                        "Please try again."
                    )

                    st.error(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except requests.exceptions.ConnectionError:

                    answer = (
                        "Unable to connect to the backend API. "
                        "Please check the deployment."
                    )

                    st.error(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except requests.exceptions.HTTPError as error:

                    st.error(f"Backend API error: {error}")

                except Exception as error:

                    st.error(f"Something went wrong: {error}")


# -----------------------------------------
# FOOTER
# -----------------------------------------

st.markdown("---")

st.caption(
    "Powered by FastAPI, Python and Streamlit"
)
