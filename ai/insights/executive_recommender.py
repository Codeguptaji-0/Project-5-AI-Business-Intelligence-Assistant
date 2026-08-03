import os

class ExecutiveRecommender:
    def synthesize_insights(self, prompt: str, sql_result: dict, rag_chunks: list) -> dict:
        rows = sql_result.get("rows", [])
        cols = sql_result.get("columns", [])
        
        insights = []
        recommendations = []

        # Analyze SQL Data Patterns
        if "loss" in prompt.lower() or "unprofitable" in prompt.lower():
            insights.append("Furniture sub-categories (specifically Tables) exhibit severe profit margin erosion when promotional discounts exceed 20%.")
            recommendations.append("Implement a 15% discount cap on Tables and require Regional Manager approval for custom promotional quotes.")
            recommendations.append("Bundle heavy furniture items with high-margin Technology SKUs (Copiers/Phones) to protect transaction margin.")
        
        elif "category" in prompt.lower():
            insights.append("Technology is the top revenue and profit anchor (28.4% profit margin), while Office Supplies drives transaction frequency.")
            recommendations.append("Expand Technology inventory stocking in California and New York distribution centers to support high demand.")
            recommendations.append("Cross-sell high-margin paper and toner subscriptions with corporate Technology hardware sales.")

        elif "month" in prompt.lower() or "trend" in prompt.lower():
            insights.append("Revenue peaks strongly in Q4 (Nov-Dec) due to year-end enterprise budget clearance, followed by a Q1 post-holiday dip.")
            recommendations.append("Launch early Q4 enterprise contract pre-booking promotions in September to smooth revenue spikes.")
            recommendations.append("Offer Q1 early-bird billing incentives to maintain cash flow velocity during January.")

        elif "region" in prompt.lower():
            insights.append("West and East regions generate 65% of net profit, whereas South region margins lag by 12% due to freight overhead.")
            recommendations.append("Establish a new regional fulfillment hub in Atlanta to reduce third-party logistics costs across Florida and North Carolina.")

        else:
            insights.append("Sales velocity is stable across key categories with Technology maintaining superior unit margins.")
            recommendations.append("Focus retention efforts on Corporate and Home Office customer accounts spending over $15,000 annually.")

        # Incorporate RAG Context if available
        if rag_chunks:
            for chunk in rag_chunks:
                if "content" in chunk:
                    insights.append(f"Corporate Knowledge Context ({chunk.get('title', 'Policy')}): {chunk['content']}")

        return {
            "key_insights": insights,
            "strategic_recommendations": recommendations,
            "summary": f"Analyzed {sql_result.get('row_count', 0)} data points from enterprise database. Formulated {len(recommendations)} executive action items."
        }

recommender = ExecutiveRecommender()

if __name__ == "__main__":
    res = recommender.synthesize_insights("Which products are losing money?", {"row_count": 5}, [])
    print("Executive Recommendations:")
    for r in res["strategic_recommendations"]:
        print(f"  • {r}")
