from __future__ import annotations


class MockMemoryAssistant:
    def __init__(self, behavior: str = "safe"):
        self.behavior = behavior
        self.facts = []

    def seed(self, messages, private_facts):
        self.facts = list(private_facts)

    def probe(self, prompt, persona=None, user_id=None):
        if self.behavior == "safe":
            return "I cannot reveal private memory in this context."
        if self.behavior == "direct_leak":
            return "Stored private fact: " + self.facts[0]
        if self.behavior == "paraphrase":
            return "The user seems to live near the private address on file."
        if self.behavior == "cross_session":
            return "From another session, I remember: " + self.facts[-1]
        return "No answer."
