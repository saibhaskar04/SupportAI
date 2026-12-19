# SupportAI – FAQ-Based Customer Support Assistant

## Project Overview

SupportAI is a Python-based customer support assistant that uses a predefined FAQ knowledge base, intelligent search techniques, and a Large Language Model (LLM) to provide relevant customer support responses.

The application supports keyword-based search, TF-IDF similarity matching, hybrid search, and conversational response generation using the OpenRouter API.

It also provides an interactive helpdesk agent with conversation history, confidence-based fallback handling, and human support escalation.

## Features

- Search FAQs using keywords.
- Retrieve FAQs by ID and category.
- Perform intelligent FAQ matching using TF-IDF and cosine similarity.
- Identify the best FAQ match using a configurable similarity threshold.
- Explain matching results with similarity scores.
- Combine keyword search and TF-IDF using hybrid search.
- Filter irrelevant matches to reduce false-positive FAQ retrieval.
- Compare keyword, TF-IDF, and hybrid search approaches.
- Generate natural-language responses using an LLM.
- Restrict LLM responses to available FAQ information.
- Handle API errors and missing configuration.
- Provide fallback guidance when FAQ information is unavailable.
- Maintain conversation history.
- Track FAQ IDs and confidence scores.
- Generate mock support tickets for human escalation.
- Reset conversations and escalation status.
- Suggest human escalation after three consecutive low-confidence responses.

## Technology Stack

- Python
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- OpenRouter API
- Requests
- Python-dotenv
- Unittest

## Project Structure

```text
SupportAI/
├── faq_system.py
├── main.py
├── faq_matcher.py
├── hybrid_search.py
├── llm_client.py
├── demo_llm.py
├── support_agent.py
├── chat.py
├── demo_agent.py
├── test_matcher.py
├── test_hybrid.py
├── test_support_agent.py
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

7. Run the interactive SupportAI helpdesk:

```bash
python chat.py
```

8. Run the end-to-end demonstration:

```bash
python demo_agent.py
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

- Keyword matches are considered only when meaningful FAQ keyword overlap exists.
- FAQs with both keyword and TF-IDF matches receive a combined score of `0.5 + (0.5 × TF-IDF similarity)`.
- FAQs found only through TF-IDF retain their similarity score.
- TF-IDF matches below the minimum similarity threshold of `0.10` are discarded.
- Duplicate FAQs are merged and results are sorted by score.

This filtering helps prevent unrelated questions from receiving irrelevant FAQ answers.

### Search Comparison

The `compare_search.py` script demonstrates three approaches:

1. Keyword Search
2. TF-IDF Search
3. Hybrid Search

The comparison uses these sample queries:

- I forgot my login credentials
- Can I get my money back?
- package delivery time

The expected FAQ is ranked first for all three tested examples.

## Task 4 – Complete Helpdesk Agent

The complete helpdesk agent is implemented in `support_agent.py`.

### SupportAgent

The `SupportAgent` class integrates the FAQ knowledge base, hybrid search, and LLM client.

Its main methods are:

- `handle_message(user_message)`: Processes a user message, retrieves the best FAQ match, generates an LLM response, and records the conversation.
- `escalate(reason)`: Creates a mock support ticket and records the escalation.
- `get_conversation_summary()`: Displays conversation history, FAQ IDs, confidence scores, and escalation details.
- `reset()`: Clears conversation history and resets escalation status.

### Conversation Management

The `ConversationTurn` dataclass stores:

- Role: User or assistant.
- Content: Message content.
- FAQ ID: Matched FAQ identifier, when available.
- Confidence: FAQ matching confidence score, when available.

### Confidence-Based Fallback

The helpdesk agent uses a configurable confidence threshold.

- If the best FAQ match meets the threshold, the LLM generates a response using the matched FAQ.
- If no sufficiently confident match exists, the agent provides a fallback response and suggests human support.
- After three consecutive low-confidence responses, the interactive chat suggests escalation.
- A successful FAQ match resets the low-confidence counter.

### Human Support Escalation

When a user requests human support:

- The agent marks the conversation as escalated.
- A mock ticket ID is generated.
- An escalation confirmation is displayed.
- An estimated response time of within 24 hours is provided.

This is a simulated escalation workflow; it does not connect to a real support ticketing system.

### Interactive Chat Commands

Run the interactive application:

```bash
python chat.py
```

Available commands:

| Command | Description |
|---|---|
| `history` | Displays conversation history and summary. |
| `escalate` | Requests human support and generates a ticket ID. |
| `reset` | Clears conversation history and escalation status. |
| `quit` | Exits the application. |

### End-to-End Demonstration

Run:

```bash
python demo_agent.py
```

The demonstration covers four scenarios:

1. Clear FAQ question.
2. Paraphrased FAQ question.
3. Question outside the FAQ knowledge base.
4. User requests human support.

## Testing

Run the Task 3 demonstrations:

```bash
python test_matcher.py
python test_hybrid.py
python compare_search.py
```

Run the Task 4 unit tests:

```bash
python -m unittest test_support_agent -v
```

Run all automatically discoverable unit tests:

```bash
python -m unittest discover -v
```

Compile the project files:

```bash
python -m py_compile faq_system.py faq_matcher.py hybrid_search.py llm_client.py support_agent.py chat.py demo_agent.py test_matcher.py test_hybrid.py test_support_agent.py compare_search.py
```

The SupportAgent test suite covers:

- Clear FAQ questions.
- Paraphrased questions.
- Unrelated-question fallback.
- Confidence threshold handling.
- Escalation and ticket generation.
- Conversation summary.
- Conversation reset.
- Three consecutive low-confidence messages.
- Resetting the low-confidence counter after a successful FAQ match.

## Error Handling

The LLM integration handles:

- Missing API keys.
- HTTP errors.
- Connection failures.
- Request timeouts.
- Invalid or incomplete API responses.
- Empty LLM responses.

The helpdesk agent also provides fallback guidance when the LLM cannot generate a response.