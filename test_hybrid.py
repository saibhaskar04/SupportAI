from faq_system import faqs
from hybrid_search import hybrid_search

queries = [
    "I forgot my login credentials",
    "Can I get my money back?",
    "package delivery time"
]

for query in queries:
    print("\n" + "=" * 60)
    print(f"Query: {query}")

    results = hybrid_search(faqs, query, top_k=3)

    for index, (faq, score) in enumerate(results, start=1):
        print(f"{index}. {faq['question']} (score: {score:.4f})")