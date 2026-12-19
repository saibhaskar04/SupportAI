
import os
from dotenv import load_dotenv

from faq_system import faqs
from llm_client import LLMClient
from support_agent import SupportAgent


def display_result(agent, question):
    print(f"\nUser: {question}")

    response = agent.handle_message(question)

    print(f"\nSupportAI: {response}")

    last_turn = agent.conversation_history[-1]

    print(f"\nFAQ ID: {last_turn.faq_id or 'No confident match'}")
    print(f"Confidence: {last_turn.confidence:.4f}")


def main():
    load_dotenv()

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise ValueError("OpenRouter API key is missing from .env")

    client = LLMClient(
        api_key=api_key,
        model="openrouter/free"
    )

    agent = SupportAgent(
        faqs=faqs,
        llm_client=client,
        confidence_threshold=0.15
    )

    print("\n" + "=" * 60)
    print("             SupportAI - End-to-End Demo")
    print("=" * 60)

    # Scenario 1: Clear FAQ question
    print("\nSCENARIO 1: Clear FAQ Question")
    display_result(agent, "How do I reset my password?")

    # Scenario 2: Paraphrased FAQ question
    print("\n" + "-" * 60)
    print("SCENARIO 2: Paraphrased Question")
    agent.reset()
    display_result(agent, "I cannot access my account because I forgot my login password.")

    # Scenario 3: Question outside the FAQ knowledge base
    print("\n" + "-" * 60)
    print("SCENARIO 3: Outside FAQ Scope")
    agent.reset()
    display_result(agent, "What is the capital city of France?")

    # Scenario 4: User requests human support
    print("\n" + "-" * 60)
    print("SCENARIO 4: User Requests Human Support")
    agent.reset()

    print("\nUser: I want to speak with a human support representative.")

    response = agent.escalate(
        reason="User explicitly requested human support"
    )

    print(f"\nSupportAI: {response}")

    print("\nConversation Summary:")
    print(agent.get_conversation_summary())

    print("\n" + "=" * 60)
    print("             End-to-End Demo Completed")
    print("=" * 60)


if __name__ == "__main__":
    main()
