# SupportAI – FAQ-Based Customer Support Assistant

## Project Overview

SupportAI is a customer support assistant that uses a predefined FAQ knowledge base and a Large Language Model (LLM) to generate friendly, relevant responses to customer questions.

The system first searches the FAQ knowledge base for the most relevant question and then uses OpenRouter to generate a conversational response based on the matched FAQ.

## Features

- Search FAQs using keywords.
- Retrieve FAQs by ID and category.
- Match user questions with relevant FAQ entries.
- Generate natural-language responses using an LLM.
- Restrict responses to official FAQ information.
- Handle missing API keys and API request errors.
- Provide fallback guidance when FAQ information is incomplete.

## Technology Stack

- Python
- OpenRouter API
- `requests`
- `python-dotenv`
- `openrouter/free` model routing

## Project Structure

```text
SupportAI/
├── faq_system.py
├── main.py
├── llm_client.py
├── demo_llm.py
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## Setup Instructions

1. Clone the repository.
2. Install dependencies:

```bash
pip install requests python-dotenv
```

3. Create a `.env` file in the project directory:

```env
OPENROUTER_API_KEY=your_actual_api_key
```

4. Run the FAQ knowledge base demonstration:

```bash
python main.py
```

5. Run the LLM-integrated demonstration:

```bash
python demo_llm.py
```

## LLM Integration

The `LLMClient` class handles communication with the OpenRouter API.

It provides:

- `generate()`: Sends prompts to the OpenRouter chat completions endpoint and returns the generated response.
- `generate_faq_response()`: Generates a customer-friendly answer using the user's question and the matched FAQ entry.

The project uses `openrouter/free` as its model routing option instead of the assignment's recommended `openai/gpt-4o-mini`.

## Prompt Design

The system prompt instructs the LLM to:

1. Answer only using the official FAQ information.
2. Avoid inventing facts or unsupported solutions.
3. Use a friendly and professional customer-support tone.
4. Keep responses under 150 words.
5. Explain when the available FAQ information is incomplete.
6. Recommend contacting the support team when the FAQ does not provide sufficient information.

### Handling Incomplete FAQs

If the matched FAQ does not contain enough information to answer the user's question, the LLM should explain the limitation and suggest contacting the support team rather than inventing an answer.

## Error Handling

The application handles:

- Missing API keys.
- HTTP errors, including authentication errors.
- Connection failures.
- Request timeouts.
- Invalid or incomplete API responses.

## Testing

The LLM demonstration tests questions about:

- Password recovery.
- Subscription refunds.

Both questions are matched against the FAQ knowledge base before generating responses through OpenRouter.