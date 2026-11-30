class Database:
    """Append-only log with an in-memory hash index."""

    def __init__(self, path):
        self.path = path
        self.index = {}

    def set(self, key, value):
        with open(self.path, "a", encoding="utf-8") as log:
            log.write(f"{key},{value}\n")
        self.index[key] = value
        return "OK"

    def get(self, key):
        return self.index.get(key)

    def delete(self, key):
        self.set(key, "__tombstone__")
        self.index.pop(key, None)
