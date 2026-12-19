
import re

# FAQ Knowledge Base
faqs = [
    {
        "id": "faq-001",
        "category": "Account",
        "question": "How do I reset my password?",
        "answer": "Click 'Forgot Password' on the login page. Enter your registered email address and check your inbox for a reset link valid for 24 hours.",
        "keywords": ["password", "reset", "forgot", "login", "account"]
    },
    {
        "id": "faq-002",
        "category": "Billing",
        "question": "What is your refund policy?",
        "answer": "We offer full refunds within 30 days of purchase for unused subscriptions. Partial refunds are available for annual plans cancelled after 30 days.",
        "keywords": ["refund", "money", "billing", "payment", "cancel"]
    },
    {
        "id": "faq-003",
        "category": "Account",
        "question": "How do I update my email address?",
        "answer": "Log in to your account, navigate to Account Settings, and select Edit Email. Verify your new email address using the confirmation link.",
        "keywords": ["email", "update", "change", "account", "settings"]
    },
    {
        "id": "faq-004",
        "category": "Technical Support",
        "question": "What should I do if the application is not working?",
        "answer": "Try restarting the application and checking your internet connection. If the problem continues, contact our technical support team.",
        "keywords": ["application", "not working", "error", "technical", "internet", "issue"]
    },
    {
        "id": "faq-005",
        "category": "Billing",
        "question": "How can I download my invoice?",
        "answer": "Log in to your account, open the Billing section, and select the required transaction. Click Download Invoice to save your invoice.",
        "keywords": ["invoice", "download", "billing", "receipt", "payment"]
    },
    {
    "id": "faq-006",
    "category": "Shipping",
    "question": "How long does shipping take?",
    "answer": "Delivery time depends on the destination and shipping method. You can check your order confirmation or tracking details for the estimated delivery date.",
    "keywords": ["shipping", "delivery", "package", "order", "tracking", "arrival"]
    }
]



def search_by_keyword(faqs, query):
    """
    Search FAQs using query words against keywords,
    questions, and categories.

    Prioritizes matches in FAQ keywords and avoids
    common words producing irrelevant results.
    """

    # Ignore common words that do not carry search meaning.
    stop_words = {"my", "the", "a", "an", "is", "how", "do", "i"}

    query_words = set(re.findall(r"\b\w+\b", query.lower()))
    query_words -= stop_words

    results = []

    for faq in faqs:

        # Match query words against all required fields.
        keyword_text = " ".join(faq["keywords"]).lower()
        question_text = faq["question"].lower()
        category_text = faq["category"].lower()

        keyword_words = set(re.findall(r"\b\w+\b", keyword_text))
        question_words = set(re.findall(r"\b\w+\b", question_text))
        category_words = set(re.findall(r"\b\w+\b", category_text))

        # Give keyword matches higher priority.
        keyword_hits = len(query_words & keyword_words)
        question_hits = len(query_words & question_words)
        category_hits = len(query_words & category_words)

        score = (keyword_hits * 3) + (question_hits * 2) + category_hits

        if score > 0:
            results.append((score, faq))

    # Sort by relevance score, highest first.
    results.sort(key=lambda item: item[0], reverse=True)

    return [faq for score, faq in results]


def get_faq_by_id(faqs, faq_id):
    """
    Find and return an FAQ using its unique ID.
    Returns None if the ID does not exist.
    """

    for faq in faqs:
        if faq["id"] == faq_id:
            return faq

    return None


def get_faqs_by_category(faqs, category):
    """
    Return all FAQs belonging to a category.
    Category comparison is case-insensitive.
    """

    return [
        faq for faq in faqs
        if faq["category"].lower() == category.lower()
    ]
