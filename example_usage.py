#!/usr/bin/env python3
"""
Example usage of the Real Housewives SPO Correlator
Shows how to integrate the correlation engine into your blog workflow
"""

from housewives_spo_correlator import HousewivesSPOCorrelator


def example_blog_post_generation():
    """Example: Generate content for a blog post"""
    correlator = HousewivesSPOCorrelator()

    # Get correlation for a specific topic
    topic = "permissions"
    correlation = correlator.get_correlation(topic)

    if correlation:
        # Generate blog post outline
        print("=" * 80)
        print("BLOG POST OUTLINE")
        print("=" * 80)
        print(f"\nTitle: Understanding SharePoint {correlation['spo_term'].title()}")
        print(f"Subtitle: Explained Through {correlation['housewives_analogy']}")
        print(f"\nIntro Hook: {correlation['explanation']}")
        print("\nKey Points to Cover:")
        for i, point in enumerate(correlation['supporting_data'], 1):
            print(f"  {i}. {point}")
        print(f"\nConclusion Example: {correlation['example']}")
        print("\n" + "=" * 80)


def example_multiple_correlations():
    """Example: Get multiple related correlations for a comprehensive post"""
    correlator = HousewivesSPOCorrelator()

    related_terms = ["permissions", "inheritance", "external sharing"]

    print("\n" + "=" * 80)
    print("COMPREHENSIVE POST: SharePoint Security Explained")
    print("=" * 80)

    for term in related_terms:
        correlation = correlator.get_correlation(term)
        if correlation:
            print(f"\n## {correlation['spo_term'].title()}")
            print(f"**Housewives Analogy:** {correlation['housewives_analogy']}")
            print(f"{correlation['explanation']}\n")


def example_content_search():
    """Example: Search for terms related to a concept"""
    correlator = HousewivesSPOCorrelator()

    # Find all terms related to "document"
    search_keyword = "document"
    all_terms = correlator.get_all_terms()

    matching_terms = [term for term in all_terms if search_keyword in term]

    print("\n" + "=" * 80)
    print(f"Terms related to '{search_keyword}':")
    print("=" * 80)

    for term in matching_terms:
        correlation = correlator.get_correlation(term)
        print(f"\n• {term.upper()}")
        print(f"  Analogy: {correlation['housewives_analogy']}")


def example_api_style_usage():
    """Example: Using the correlator as an API"""
    correlator = HousewivesSPOCorrelator()

    # Programmatic access
    correlation = correlator.get_correlation("workflows")

    # Extract specific fields for your application
    data = {
        "term": correlation['spo_term'],
        "analogy": correlation['housewives_analogy'],
        "short_description": correlation['explanation'],
        "examples": correlation['supporting_data']
    }

    print("\n" + "=" * 80)
    print("API-STYLE DATA EXTRACTION")
    print("=" * 80)
    print(f"\nTerm: {data['term']}")
    print(f"Analogy: {data['analogy']}")
    print(f"Description: {data['short_description']}")
    print("\nExamples:")
    for example in data['examples']:
        print(f"  - {example}")


def example_markdown_export():
    """Example: Export correlations as markdown for blog posts"""
    correlator = HousewivesSPOCorrelator()

    correlation = correlator.get_correlation("versioning")

    markdown = f"""
# {correlation['spo_term'].title()}

## 🎬 The Housewives Way: {correlation['housewives_analogy']}

{correlation['explanation']}

### Supporting Evidence

"""
    for i, point in enumerate(correlation['supporting_data'], 1):
        markdown += f"{i}. {point}\n"

    markdown += f"\n### Real Example\n\n> {correlation['example']}\n"

    print("\n" + "=" * 80)
    print("MARKDOWN OUTPUT")
    print("=" * 80)
    print(markdown)


if __name__ == "__main__":
    print("🍷 Real Housewives SPO Correlator - Example Usage\n")

    # Run all examples
    example_blog_post_generation()
    example_multiple_correlations()
    example_content_search()
    example_api_style_usage()
    example_markdown_export()

    print("\n" + "=" * 80)
    print("✅ All examples completed!")
    print("Use these patterns in your blog workflow")
    print("=" * 80)
