class Cache:
    def __init__(self):
        self.entries = {}

    def read(self, key):
        return self.entries.get(key)

    def store(self, key, record):
        self.entries[key] = record

    def invalidate(self, key):
        self.entries.pop(key, None)
