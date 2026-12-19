
import os
from dotenv import load_dotenv

from faq_system import faqs, search_by_keyword
from llm_client import LLMClient


# Load API configuration
load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("OpenRouter API key is missing from .env")


# Initialize the LLM client
client = LLMClient(
    api_key=api_key,
    model="openrouter/free"
)


def ask_support_ai(user_question):
    """
    Find the best matching FAQ and generate a
    conversational response using the LLM.
    """

    print(f"\nQuestion: {user_question}")

    # Search existing FAQ knowledge base from Task 1.
    matching_faqs = search_by_keyword(faqs, user_question)

    if not matching_faqs:
        print("\nNo matching FAQ found.")
        return

    # Select the highest-ranked FAQ.
    best_faq = matching_faqs[0]

    print(f"\nMatched FAQ: {best_faq['question']}")

    try:
        # Generate a response using the matched FAQ.
        answer = client.generate_faq_response(
            user_question=user_question,
            faq_entry=best_faq
        )

        print("\nSupportAI Response:")
        print(answer)

    except RuntimeError as error:
        print(f"\nUnable to generate response: {error}")


# Demonstration with two different questions.
if __name__ == "__main__":

    questions = [
        "I can't remember my login password",
        "How can I get a refund for my subscription?"
    ]

    for question in questions:
        ask_support_ai(question)
        print("\n" + "-" * 70)
