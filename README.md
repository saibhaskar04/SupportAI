# SupportAI – FAQ-Based Customer Support Assistant

## Project Overview

SupportAI is a Python-based customer support assistant that uses a predefined FAQ knowledge base, intelligent search techniques, and a Large Language Model (LLM) to provide relevant customer support responses.

The application supports keyword-based search, TF-IDF similarity matching, hybrid search, and conversational response generation using the OpenRouter API.

## Features

- Search FAQs using keywords.
- Retrieve FAQs by ID and category.
- Perform intelligent FAQ matching using TF-IDF and cosine similarity.
- Identify the best FAQ match using a configurable similarity threshold.
- Explain matching results with similarity scores.
- Combine keyword search and TF-IDF using hybrid search.
- Compare keyword, TF-IDF, and hybrid search approaches.
- Generate natural-language responses using an LLM.
- Restrict LLM responses to available FAQ information.
- Handle API errors and missing configuration.
- Provide fallback guidance when FAQ information is incomplete.

## Technology Stack

- Python
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- OpenRouter API
- Requests
- Python-dotenv

## Project Structure

```text
SupportAI/
├── faq_system.py
├── main.py
├── faq_matcher.py
├── hybrid_search.py
├── llm_client.py
├── demo_llm.py
├── test_matcher.py
├── test_hybrid.py
├── compare_search.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup Instructions

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project directory:

```env
OPENROUTER_API_KEY=your_actual_api_key
```

5. Run the FAQ knowledge base demonstration:

```bash
python main.py
```

6. Run the LLM-integrated demonstration:

```bash
python demo_llm.py
```

## Task 1 – FAQ Knowledge Base

The FAQ knowledge base is implemented in `faq_system.py`.

It provides:

- `search_by_keyword()`: Searches FAQs using keywords.
- `get_faq_by_id()`: Retrieves an FAQ using its unique ID.
- `get_faqs_by_category()`: Retrieves FAQs belonging to a category.

## Task 2 – OpenRouter LLM Integration

The `LLMClient` class in `llm_client.py` handles communication with the OpenRouter API.

It provides:

- `generate()`: Sends prompts to the OpenRouter chat completions endpoint.
- `generate_faq_response()`: Generates customer-friendly answers using the matched FAQ.

The project uses `openrouter/free` as its model routing option.

### Prompt Design

The system prompt instructs the LLM to:

1. Answer only using the official FAQ information.
2. Avoid inventing unsupported facts.
3. Use a friendly and professional customer-support tone.
4. Keep responses under 150 words.
5. Explain when the available FAQ information is incomplete.
6. Recommend contacting the support team when necessary.

## Task 3 – Intelligent FAQ Matching

The `FAQMatcher` class is implemented in `faq_matcher.py`.

### TF-IDF Matching

- Builds a TF-IDF index using FAQ questions and keywords.
- Uses English stop-word removal.
- Converts user queries into TF-IDF vectors.
- Calculates cosine similarity between queries and FAQ entries.
- Returns the highest-ranked matching FAQs.

### Available Methods

- `match(query, top_k=3)`: Returns the top matching FAQs with similarity scores.
- `best_match(query, threshold=0.15)`: Returns the best match if it meets the threshold.
- `explain_match(query)`: Displays the top three matches with their scores.

### Hybrid Search

The `hybrid_search()` function in `hybrid_search.py` combines keyword search and TF-IDF similarity.

Scoring approach:

- Keyword-matched FAQs receive a base score of 0.5.
- When an FAQ is found by both methods, its score is calculated as 0.5 + (0.5 × TF-IDF similarity).
- FAQs found only through TF-IDF retain their similarity score.
- Duplicate FAQs are merged and results are sorted by score.

### Search Comparison

The `compare_search.py` script demonstrates three approaches:

1. Keyword Search
2. TF-IDF Search
3. Hybrid Search

The comparison uses these sample queries:

- I forgot my login credentials
- Can I get my money back?
- package delivery time

The expected FAQ is ranked first for all three queries in the tested examples.

## Testing

Run the following commands to test the implementations:

```bash
python test_matcher.py
python test_hybrid.py
python compare_search.py
```

The tests demonstrate FAQ retrieval, similarity scoring, hybrid ranking, and comparison between search approaches.

## Error Handling

The LLM integration handles:

- Missing API keys.
- HTTP errors.
- Connection failures.
- Request timeouts.
- Invalid or incomplete API responses.