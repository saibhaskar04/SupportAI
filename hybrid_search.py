from faq_matcher import FAQMatcher
from faq_system import search_by_keyword

def hybrid_search(faqs, query, top_k=3):
    if not query.strip():
        return []

    matcher = FAQMatcher(faqs)

    keyword_results = search_by_keyword(faqs, query)
    tfidf_results = matcher.match(query, top_k=len(faqs))

    combined_results = {}

    # Only accept keyword results when they have
    # meaningful overlap with FAQ keywords.
    query_words = set(query.lower().split())

    stop_words = {
        "my", "the", "a", "an", "is", "how", "do",
        "i", "what", "can", "you", "please", "for",
        "to", "of", "with", "and", "your"
    }

    query_words -= stop_words

    for faq in keyword_results:
        faq_keywords = set(
            word.lower() for word in faq["keywords"]
        )

        meaningful_hits = query_words & faq_keywords

        if meaningful_hits:
            combined_results[faq["id"]] = {
                "faq": faq,
                "score": 0.5
            }

    # Add TF-IDF results only when similarity is meaningful.
    for faq, tfidf_score in tfidf_results:
        if tfidf_score < 0.10:
            continue

        faq_id = faq["id"]

        if faq_id in combined_results:
            combined_results[faq_id]["score"] = (
                0.5 + (tfidf_score * 0.5)
            )
        else:
            combined_results[faq_id] = {
                "faq": faq,
                "score": tfidf_score
            }

    results = [
        (item["faq"], round(item["score"], 4))
        for item in combined_results.values()
    ]

    results.sort(key=lambda item: item[1], reverse=True)

    return results[:max(0, top_k)]
