from faq_system import faqs, search_by_keyword
from faq_matcher import FAQMatcher
from hybrid_search import hybrid_search

matcher = FAQMatcher(faqs)

queries = [
    "I forgot my login credentials",
    "Can I get my money back?",
    "package delivery time"
]

for query in queries:
    print("\n" + "=" * 70)
    print(f"QUERY: {query}")
    print("=" * 70)

    # Keyword Search
    print("\nKeyword Search:")
    keyword_results = search_by_keyword(faqs, query)

    for faq in keyword_results[:3]:
        print(f"- {faq['question']}")

    # TF-IDF Search
    print("\nTF-IDF Search:")
    for faq, score in matcher.match(query, top_k=3):
        print(f"- {faq['question']} (score: {score:.4f})")

    # Hybrid Search
    print("\nHybrid Search:")
    for faq, score in hybrid_search(faqs, query, top_k=3):
        print(f"- {faq['question']} (score: {score:.4f})")