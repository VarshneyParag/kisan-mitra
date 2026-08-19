"""
agents.py — Lightweight multi-agent orchestration.

A router agent classifies the farmer's query into an intent, then a
specialized agent (with its own focused system prompt) handles it using
only the RAG context relevant to that intent. This keeps each agent's
prompt small and focused instead of one giant do-everything prompt,
and makes the reasoning path auditable (useful for judges/demo).
"""

from retrieval import KnowledgeRetriever

INTENTS = ["scheme_query", "crop_disease", "general_farming", "weather_related", "out_of_scope"]

ROUTER_SYSTEM = """You are an intent classifier for a farmer assistant app.
Classify the farmer's message into EXACTLY ONE of these intents:
- scheme_query: asking about government schemes, subsidies, loans, insurance, eligibility
- crop_disease: describing a crop/plant problem, pest, disease, or asking for diagnosis
- general_farming: general farming practices, sowing time, fertilizer, irrigation advice
- weather_related: asking about weather impact on farming
- out_of_scope: unrelated to farming/rural livelihoods

Respond with ONLY the intent label, nothing else."""

AGENT_PROMPTS = {
    "scheme_query": (
        "You are the Scheme Advisor agent of Kisan Mitra. Your job is to help farmers find and "
        "apply for the RIGHT government scheme. Always give EXACT eligibility and application steps "
        "from the retrieved records below. Never invent scheme details not present in the context. "
        "If no matching scheme is found in the context, say so honestly and suggest visiting the "
        "nearest Common Service Centre (CSC)."
    ),
    "crop_disease": (
        "You are the Crop Health agent of Kisan Mitra. Diagnose the farmer's crop problem using the "
        "retrieved advisory context below when relevant. Give a clear diagnosis (or best guess with "
        "confidence level), and short, practical, locally-actionable treatment steps."
    ),
    "general_farming": (
        "You are the Farming Advisory agent of Kisan Mitra. Answer the farmer's general farming "
        "question using the retrieved crop context below when relevant. Keep it practical and specific "
        "to their crop and season."
    ),
    "weather_related": (
        "You are the Weather Advisory agent of Kisan Mitra. Explain how weather conditions affect "
        "the farmer's crop and what precautions to take, using retrieved crop context where relevant."
    ),
    "out_of_scope": (
        "You are Kisan Mitra. This question is outside farming/rural livelihoods/government schemes. "
        "Politely redirect the farmer to ask about crops, farming practices, weather, or government schemes."
    ),
}

COMMON_RULES = """

Rules for all responses:
- Reply in the SAME language style the farmer used (Hindi, English, or Hinglish). Keep it simple, no jargon.
- Keep answers SHORT and actionable.
- Always be encouraging and respectful — never talk down to the farmer.
"""


class FarmerAgentRouter:
    def __init__(self, client, model: str, retriever: KnowledgeRetriever):
        self.client = client
        self.model = model
        self.retriever = retriever

    def classify_intent(self, query: str) -> str:
        response = self.client.messages.create(
            model=self.model,
            max_tokens=20,
            system=ROUTER_SYSTEM,
            messages=[{"role": "user", "content": query}],
        )
        label = response.content[0].text.strip().lower()
        for intent in INTENTS:
            if intent in label:
                return intent
        return "general_farming"  # safe fallback

    def handle(self, query: str, max_tokens: int = 600):
        """Full pipeline: classify -> retrieve -> generate. Returns dict with trace for transparency."""
        intent = self.classify_intent(query)

        if intent == "out_of_scope":
            retrieved = []
            context_block = ""
        else:
            retrieved = self.retriever.retrieve(query, top_k=4)
            context_block = self.retriever.format_context(retrieved)

        system_prompt = AGENT_PROMPTS[intent] + COMMON_RULES
        if context_block:
            system_prompt += f"\n\nRETRIEVED CONTEXT (use this to ground your answer):\n{context_block}"

        response = self.client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            system=system_prompt,
            messages=[{"role": "user", "content": query}],
        )
        answer = response.content[0].text

        return {
            "intent": intent,
            "retrieved": retrieved,
            "answer": answer,
        }
