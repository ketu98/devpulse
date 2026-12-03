class AgentMemory:
    def __init__(self):
        self._memory = {}  # Stores key-value pairs of context data
        self._history = []  # Tracks sequence of memory updates

    def store(self, key, value, context=None):
        """Store a value with optional context."""
        self._memory[key] = value
        self._history.append({
            'key': key,
            'value': value,
            'context': context or {},
            'timestamp': self._now()
        })

    def recall(self, key, context=None):
        """Retrieve value with context matching."""
        if key in self._memory:
            return self._memory[key]
        return None

    def recall_with_context(self, context):
        """Find stored values matching provided context."""
        matches = []
        for entry in self._history:
            if entry['context'] == context:
                matches.append(entry)
        return matches

    def _now(self):
        """Simple timestamp for demonstration."""
        from datetime import datetime
        return datetime.now().isoformat()

# Example usage
if __name__ == "__main__":
    mem = AgentMemory()
    mem.store("user_name", "Alice", {"role": "agent", "session": "1"})
    mem.store("task", "research", {"priority": "high"})
    print("Recall user:", mem.recall("user_name"))
    print("Context matches:", mem.recall_with_context({"role": "agent"}))
