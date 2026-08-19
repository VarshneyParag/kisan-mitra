"""
retrieval.py — Lightweight RAG (Retrieval-Augmented Generation) layer.

Uses TF-IDF + cosine similarity to semantically retrieve the most relevant
scheme/crop records for a farmer's query, instead of dumping the entire
knowledge base into every prompt. This keeps prompts small, fast, and
grounded in the top-k most relevant facts only.
"""

import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class KnowledgeRetriever:
    def __init__(self, schemes_path: str, crops_path: str):
        with open(schemes_path, "r", encoding="utf-8") as f:
            self.schemes = json.load(f)
        with open(crops_path, "r", encoding="utf-8") as f:
            self.crops = json.load(f)

        # Build searchable text blocks per record
        self.scheme_texts = [
            f"{s['name']} {s['benefit']} {s['eligibility']} {s.get('category', '')}"
            for s in self.schemes
        ]
        self.crop_texts = [
            f"{c['crop']} {c['season']} {' '.join(c['common_issues'])} {c['advisory']}"
            for c in self.crops
        ]

        self.all_texts = self.scheme_texts + self.crop_texts
        self.all_records = (
            [("scheme", s) for s in self.schemes] +
            [("crop", c) for c in self.crops]
        )

        # Fit a single TF-IDF space over both knowledge bases
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform(self.all_texts)

    def retrieve(self, query: str, top_k: int = 4, min_score: float = 0.05):
        """Return top_k most relevant (type, record, score) tuples for a query."""
        query_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vec, self.matrix).flatten()
        ranked_idx = scores.argsort()[::-1][:top_k]

        results = []
        for idx in ranked_idx:
            if scores[idx] >= min_score:
                rtype, record = self.all_records[idx]
                results.append((rtype, record, float(scores[idx])))
        return results

    def format_context(self, results):
        """Turn retrieved records into a compact context block for the system prompt."""
        if not results:
            return "No specific matching records found in the knowledge base for this query."

        lines = []
        for rtype, record, score in results:
            if rtype == "scheme":
                lines.append(
                    f"[SCHEME | relevance {score:.2f}] {record['name']}: "
                    f"Benefit: {record['benefit']}. Eligibility: {record['eligibility']}. "
                    f"How to apply: {record['how_to_apply']}."
                )
            else:
                lines.append(
                    f"[CROP ADVISORY | relevance {score:.2f}] {record['crop']} ({record['season']}): "
                    f"Common issues: {', '.join(record['common_issues'])}. "
                    f"Advisory: {record['advisory']}."
                )
        return "\n".join(lines)
