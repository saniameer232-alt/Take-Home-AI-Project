import streamlit as st
import sys

from src.ranker import rank_products

st.title("Environment Test")

st.write("Python:")
st.write(sys.executable)

st.write("Ranker file:")
import src.ranker
st.write(src.ranker.__file__)

query = "I need a lightweight waterproof running shoe under $80"

result = rank_products(query, top_k=5)

st.write(result[["product_id", "title", "final_score"]])

st.write("P002 DATA:")

p002 = src.ranker.df[
    src.ranker.df["product_id"] == "P002"
]

st.write(
    p002[
        ["title", "description", "review_snippets"]
    ]
)
st.write("P002 waterproof check:")

p002_text = (
    src.ranker.df[
        src.ranker.df["product_id"] == "P002"
    ].iloc[0]["description"]
    + " "
    + src.ranker.df[
        src.ranker.df["product_id"] == "P002"
    ].iloc[0]["review_snippets"]
).lower()

st.write("waterproof =", "waterproof" in p002_text)
st.write("lightweight =", "lightweight" in p002_text)
st.write("running =", "running" in p002_text)