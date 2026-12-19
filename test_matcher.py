from faq_system import faqs
from faq_matcher import FAQMatcher

matcher = FAQMatcher(faqs)

queries = [
    "I forgot my login credentials",
    "Can I get my money back?",
    "package delivery time"
]

for query in queries:
    print(f"\nQuery: {query}")
    print(matcher.explain_match(query))

    best = matcher.best_match(query)

    if best:
        faq, score = best
        print(
            f"Best match: {faq['question']} "
            f"(confidence: {score:.4f})"
        )
    else:
        print("No confident match found.")