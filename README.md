
# Conversational Product Search & Recommendation

## Overview

This project is a conversational product search and recommendation system.

It takes a shopper's free-text query, extracts important requirements such as product type, use case, attributes, and budget, retrieves relevant products, and ranks them based on the user's requirements.

The system also uses product reviews to identify potential contradictions. For example, if a customer asks for a waterproof running shoe but reviews indicate that a product gets wet in rain, the system shows a warning.

An optional upsell is also provided when it is genuinely relevant to the user's request.

---

## Main Features

- Free-text product search
- Attribute extraction from natural language
- Product type and use-case detection
- Budget-aware ranking
- TF-IDF based product retrieval
- Review-aware contradiction handling
- Product recommendations and alternatives
- Relevant upsell recommendations
- Streamlit conversational interface
- CSV-based product dataset

---

## System Workflow

```text
User Query
    ↓
Query Processing
    ↓
Attribute Extraction
    ↓
Product Retrieval
    ↓
Product-Type Filtering
    ↓
Review-Aware Ranking
    ↓
Best Match + Other Options
    ↓
Relevant Upsell
````

---

## Project Structure

```text
Take-Home-AI-Project/
│
├── app.py
├── create_dataset.py
├── save_results.py
├── README.md
├── recommendation_results.csv
│
├── data/
│   └── amazon_dataset_curated.csv
│
└── src/
    ├── query_processor.py
    ├── retriever.py
    └── ranker.py
```

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* TF-IDF
* Streamlit
* Python-dotenv

---

## How the System Works

### 1. Query Processing

The user's natural-language query is converted into structured requirements.

For example:

```text
I need a lightweight waterproof running shoe under $70
```

can be interpreted as:

```json
{
  "budget": 70,
  "waterproof": true,
  "lightweight": true,
  "use": "running",
  "product_type": "shoe"
}
```

---

### 2. Product Retrieval

The system uses TF-IDF retrieval to find products that are textually relevant to the user's query.

Title, description, and review information are used as product text.

---

### 3. Product Filtering

After retrieval, product-type rules remove clearly unrelated products.

For example, a request for running shoes should return footwear products rather than blankets, building blocks, or food containers.

---

### 4. Ranking

Retrieved products are ranked using the user's requirements.

The ranking considers factors such as:

* Query relevance
* Product type
* Requested use
* Requested attributes
* Budget
* Product rating
* Review conflicts

Budget-aware ranking allows the system to prefer an appropriate product within the user's budget while still showing stronger alternatives when relevant.

---

### 5. Review-Aware Contradiction Handling

Reviews are checked for conflicts with the user's requirements.

Example:

```text
User:
I need a waterproof running shoe for rainy weather
```

A product may have good general ratings but reviews can indicate:

```text
Feet get wet quickly in rain
```

The system then displays a warning rather than treating the product as an unconditional match.

---

### 6. Upselling

The system provides an optional upgrade only when it is relevant to the product request.

For wireless earbuds, the system can show:

```text
SonicPulse Pro Wireless Earbuds

Upgrade for $35.00 more.

Why:
The Pro model adds active noise cancellation,
transparency mode, and up to 30 hours of battery life.
```

The upsell includes both the additional cost and the benefits of upgrading.

---

## Example Queries

### Example 1: Wireless Earbuds

```text
I need wireless earbuds
```

Result:

```text
Best Match:
SonicPulse Pro Wireless Earbuds
$59.99
Rating: 4.5 / 5

Other Option:
SonicPulse Lite Wireless Earbuds
$24.99
Rating: 4.2 / 5

Optional Upgrade:
SonicPulse Pro Wireless Earbuds
$35.00 more
```

---

### Example 2: Budget-Aware Search

```text
I need a running shoe under $70
```

Result:

```text
Best Match:
TrailFox Lightweight Trail Runner
$64.99
Rating: 4.3 / 5

Within your budget.
```

The system also shows other relevant running-shoe alternatives.

---

### Example 3: Waterproof Requirement

```text
I need a waterproof running shoe for rainy weather
```

Result:

```text
Best Match:
StormGuard Lightweight Waterproof Running Shoe
$89.50
Rating: 4.4 / 5

It matches the running requirement.
It matches the waterproof requirement.
```

The system also warns about products whose reviews indicate poor performance in rain.

---

### Example 4: Review-Only Search

```text
what do reviews say about TrailFox in rain
```

The system returns review evidence and identifies the rain-related concern from customer reviews.

---

## Handling Ambiguity

If a shopper provides a vague request such as:

```text
I need something nice
```

the system asks for clarification instead of making an arbitrary recommendation.

For example:

```text
What type of product are you looking for?

For example:
running shoes, wireless earbuds,
outdoor products, or another product.
```

---

## Running the Project

### 1. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run the Streamlit application

```powershell
streamlit run app.py
```

The application will open in the browser.

---

## Testing

The system was tested using representative conversational queries covering:

* Product retrieval
* Product-type filtering
* Budget constraints
* Attribute matching
* Review-only queries
* Review contradiction handling
* Relevant upselling
* Ambiguous queries

---

## Conclusion

This project demonstrates a simple conversational product recommendation pipeline that combines natural-language query processing, TF-IDF retrieval, rule-based filtering, ranking, review-aware reasoning, and a Streamlit interface.

The approach is intentionally lightweight and interpretable while supporting practical recommendation scenarios such as budget constraints, product attributes, review evidence, and relevant upgrades.
