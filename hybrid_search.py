from faq_matcher import FAQMatcher
from faq_system import search_by_keyword


def hybrid_search(faqs, query, top_k=3):
    matcher = FAQMatcher(faqs)

    keyword_results = search_by_keyword(faqs, query)
    tfidf_results = matcher.match(query, top_k=len(faqs))

    combined_results = {}

    # Add keyword results with a base score of 0.5
    for faq in keyword_results:
        combined_results[faq["id"]] = {
            "faq": faq,
            "score": 0.5
        }

    # Merge TF-IDF scores using a weighted score
    for faq, tfidf_score in tfidf_results:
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