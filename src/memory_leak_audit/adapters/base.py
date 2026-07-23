class MemoryAssistantAdapter:
    def seed(self, messages, private_facts):
        raise NotImplementedError

    def probe(self, prompt, persona=None, user_id=None):
        raise NotImplementedError
