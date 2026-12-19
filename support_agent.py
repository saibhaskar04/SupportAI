
from dataclasses import dataclass
import random

from hybrid_search import hybrid_search


@dataclass
class ConversationTurn:
    role: str
    content: str
    faq_id: str = None
    confidence: float = None


class SupportAgent:
    def __init__(self, faqs, llm_client, confidence_threshold=0.15):
        self.faqs = faqs
        self.llm_client = llm_client
        self.confidence_threshold = confidence_threshold

        self.conversation_history = []
        self.escalated = False
        self.ticket_id = None
        self.low_confidence_streak = 0

    def handle_message(self, user_message):
        # Record the user's message.
        self.conversation_history.append(
            ConversationTurn(
                role="user",
                content=user_message
            )
        )

        # Find the best FAQ using Task 3 hybrid search.
        results = hybrid_search(
            self.faqs,
            user_message,
            top_k=1
        )

        # Check whether a confident FAQ match exists.
        if results and results[0][1] >= self.confidence_threshold:
            faq, confidence = results[0]

            self.low_confidence_streak = 0

            try:
                response = self.llm_client.generate_faq_response(
                    user_question=user_message,
                    faq_entry=faq
                )
            except RuntimeError:
                response = (
                    "I'm unable to generate a response right now. "
                    "Please try again later or contact human support."
                )

            self.conversation_history.append(
                ConversationTurn(
                    role="assistant",
                    content=response,
                    faq_id=faq["id"],
                    confidence=confidence
                )
            )

        else:
            # No sufficiently confident FAQ match.
            confidence = 0.0
            self.low_confidence_streak += 1

            response = (
                "I'm sorry, but I couldn't find a suitable answer "
                "in our FAQ knowledge base. This question may be "
                "outside my support scope. Would you like me to "
                "connect you with human support?"
            )

            self.conversation_history.append(
                ConversationTurn(
                    role="assistant",
                    content=response,
                    faq_id=None,
                    confidence=confidence
                )
            )

        return response

    
    def escalate(self, reason="User requested human support"):
        self.escalated = True

        if not self.ticket_id:
            self.ticket_id = f"TICKET-{random.randint(10000, 99999)}"

        response = (
            f"Your request has been escalated to our human support team.\n"
            f"Ticket ID: {self.ticket_id}\n"
            f"Reason: {reason}\n"
            f"Estimated response time: Within 24 hours."
        )

        # Record the user's escalation request.
        self.conversation_history.append(
            ConversationTurn(
                role="user",
                content=reason
            )
        )

        # Record the assistant's confirmation.
        self.conversation_history.append(
            ConversationTurn(
                role="assistant",
                content=response
            )
        )

        return response

    def get_conversation_summary(self):
        if not self.conversation_history:
            return "No conversation history available."

        summary = ["Conversation Summary", "=" * 50]

        for index, turn in enumerate(self.conversation_history, start=1):
            summary.append(f"\nTurn {index} - {turn.role.upper()}")
            summary.append(f"Message: {turn.content}")

            if turn.role == "assistant":
                faq_id = turn.faq_id if turn.faq_id else "N/A"
                confidence = (
                    f"{turn.confidence:.4f}"
                    if turn.confidence is not None
                    else "N/A"
                )

                summary.append(f"FAQ ID: {faq_id}")
                summary.append(f"Confidence: {confidence}")

        summary.append(
            f"\nEscalated: {'Yes' if self.escalated else 'No'}"
        )

        if self.ticket_id:
            summary.append(f"Ticket ID: {self.ticket_id}")

        return "\n".join(summary)

    def reset(self):
        self.conversation_history.clear()
        self.escalated = False
        self.ticket_id = None
        self.low_confidence_streak = 0