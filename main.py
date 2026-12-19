
from faq_system import (
    faqs,
    search_by_keyword,
    get_faq_by_id,
    get_faqs_by_category
)


def display_results(query):
    """
    Display matching FAQs for a given search query.
    """

    print(f"\nQuery: {query}")

    results = search_by_keyword(faqs, query)

    if not results:
        print("  No matching FAQs found.")
        return

    for faq in results:
        print(f"  [{faq['category']}] {faq['question']}")
        print(f"  → {faq['answer']}")


# Test 1: Password search
display_results("forgot my password")

# Test 2: Refund search
display_results("refund")

# Test 3: No matching FAQ
display_results("weather today")


# Test 4: Search FAQ using ID
print("\nSearching FAQ by ID:")

faq = get_faq_by_id(faqs, "faq-001")

if faq:
    print(f"  Question: {faq['question']}")
else:
    print("  FAQ not found.")


# Test 5: Search FAQs using category
print("\nSearching FAQs by Category: Billing")

billing_faqs = get_faqs_by_category(faqs, "Billing")

for faq in billing_faqs:
    print(f"  [{faq['category']}] {faq['question']}")
