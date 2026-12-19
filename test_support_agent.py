
import unittest

from faq_system import faqs
from support_agent import SupportAgent


class FakeLLMClient:
    """Mock LLM client to avoid real API calls during tests."""

    def generate_faq_response(self, user_question, faq_entry):
        return f"Mock answer for: {faq_entry['question']}"


class TestSupportAgent(unittest.TestCase):

    def setUp(self):
        self.agent = SupportAgent(
            faqs=faqs,
            llm_client=FakeLLMClient(),
            confidence_threshold=0.15
        )

    def test_clear_faq_question(self):
        response = self.agent.handle_message(
            "How do I reset my password?"
        )

        self.assertIn("Mock answer", response)

        assistant_turn = self.agent.conversation_history[-1]

        self.assertEqual(assistant_turn.faq_id, "faq-001")
        self.assertGreaterEqual(assistant_turn.confidence, 0.15)

    def test_paraphrased_question(self):
        self.agent.handle_message(
            "I forgot my login password"
        )

        assistant_turn = self.agent.conversation_history[-1]

        self.assertEqual(assistant_turn.faq_id, "faq-001")

    def test_unrelated_question_fallback(self):
        response = self.agent.handle_message(
            "What is the capital city of France?"
        )

        self.assertIn("outside my support scope", response)

        assistant_turn = self.agent.conversation_history[-1]

        self.assertIsNone(assistant_turn.faq_id)
        self.assertEqual(assistant_turn.confidence, 0.0)

    def test_low_confidence_threshold(self):
        agent = SupportAgent(
            faqs=faqs,
            llm_client=FakeLLMClient(),
            confidence_threshold=0.95
        )

        response = agent.handle_message(
            "How do I reset my password?"
        )

        self.assertIn("outside my support scope", response)
        self.assertEqual(agent.low_confidence_streak, 1)

    def test_escalation(self):
        response = self.agent.escalate()

        self.assertTrue(self.agent.escalated)
        self.assertIn("TICKET-", response)
        self.assertIn("Within 24 hours", response)

    def test_conversation_summary(self):
        self.agent.handle_message(
            "How do I reset my password?"
        )

        summary = self.agent.get_conversation_summary()

        self.assertIn("faq-001", summary)
        self.assertIn("Confidence:", summary)
        self.assertIn("USER", summary)
        self.assertIn("ASSISTANT", summary)

    def test_reset(self):
        self.agent.handle_message(
            "How do I reset my password?"
        )

        self.agent.escalate()
        self.agent.reset()

        self.assertEqual(self.agent.conversation_history, [])
        self.assertFalse(self.agent.escalated)
        self.assertIsNone(self.agent.ticket_id)
        self.assertEqual(self.agent.low_confidence_streak, 0)

    def test_three_consecutive_low_confidence_messages(self):
        unrelated_questions = [
            "What is the capital city of France?",
            "Who won the FIFA World Cup?",
            "Tell me a joke"
        ]

        for question in unrelated_questions:
            self.agent.handle_message(question)

        self.assertEqual(self.agent.low_confidence_streak, 3)

    def test_high_confidence_resets_low_confidence_streak(self):
        self.agent.handle_message("Tell me a joke")
        self.agent.handle_message("Who won the FIFA World Cup?")

        self.assertEqual(self.agent.low_confidence_streak, 2)

        self.agent.handle_message("How do I reset my password?")

        self.assertEqual(self.agent.low_confidence_streak, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
