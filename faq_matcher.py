
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class FAQMatcher:
    """
    Match user questions with FAQs using TF-IDF and cosine similarity.
    """

    def __init__(self, faqs):
        self.faqs = faqs

        # Combine each FAQ question and keywords into one document.
        corpus = [
            f"{faq['question']} {' '.join(faq['keywords'])}"
            for faq in self.faqs
        ]

        # Create and build the TF-IDF index.
        self.vectorizer = TfidfVectorizer(
            stop_words="english"
        )
        self.faq_vectors = self.vectorizer.fit_transform(corpus)

    def match(self, query, top_k=3):
        """
        Return the top K FAQs with cosine similarity scores.
        """

        if not query.strip():
            return []

        query_vector = self.vectorizer.transform([query])

        # Calculate similarity between query and every FAQ.
        similarities = cosine_similarity(
            query_vector,
            self.faq_vectors
        )[0]

        results = []

        for index, score in enumerate(similarities):
            results.append((
                self.faqs[index],
                round(float(score), 4)
            ))

        # Sort by confidence score, highest first.
        results.sort(key=lambda item: item[1], reverse=True)

        return results[:max(0, top_k)]

    def best_match(self, query, threshold=0.15):
        """
        Return the best FAQ if its score meets the threshold.
        Otherwise, return None.
        """

        results = self.match(query, top_k=1)

        if not results:
            return None

        faq, score = results[0]

        if score >= threshold:
            return faq, score

        return None

    def explain_match(self, query):
        """
        Display the top three FAQ matches with confidence scores.
        """

        results = self.match(query, top_k=3)

        if not results:
            return "No matching FAQs found."

        output = []

        for index, (faq, score) in enumerate(results, start=1):
            output.append(
                f"{index}. [{score:.4f}] {faq['question']}"
            )

        return "\n".join(output)
