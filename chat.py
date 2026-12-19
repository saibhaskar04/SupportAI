
import os
from dotenv import load_dotenv

from faq_system import faqs
from llm_client import LLMClient
from support_agent import SupportAgent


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

    print("\n" + "=" * 55)
    print("             Welcome to SupportAI")
    print("       Your Intelligent Customer Support Agent")
    print("=" * 55)
    print("\nAsk me anything about our support FAQs.")
    print("Commands: history | escalate | reset | quit")
    print("-" * 55)

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            print("Please enter a message.")
            continue

        command = user_input.lower()

        if command == "quit":
            print("\nThank you for using SupportAI. Goodbye!")
            break

        elif command == "history":
            print("\n" + agent.get_conversation_summary())

        elif command == "escalate":
            print("\nSupportAI:")
            print(agent.escalate())

        elif command == "reset":
            agent.reset()
            print("\nConversation has been reset.")

        else:
            try:
                response = agent.handle_message(user_input)

                print("\nSupportAI:")
                print(response)

                # Display metadata from the latest assistant turn.
                last_turn = agent.conversation_history[-1]

                faq_id = last_turn.faq_id or "No confident match"
                confidence = (
                    last_turn.confidence
                    if last_turn.confidence is not None
                    else 0.0
                )

                print(f"\nFAQ ID: {faq_id}")
                print(f"Confidence: {confidence:.4f}")

                # Suggest escalation after three consecutive
                # low-confidence responses.
                if agent.low_confidence_streak >= 3:
                    print(
                        "\nSupportAI: I've been unable to find "
                        "suitable answers to your last three questions. "
                        "Type 'escalate' to contact human support."
                    )

            except Exception as error:
                print(f"\nAn unexpected error occurred: {error}")


if __name__ == "__main__":
    main()
