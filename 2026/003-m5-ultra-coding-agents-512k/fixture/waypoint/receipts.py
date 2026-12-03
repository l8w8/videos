class Receipts:
    def __init__(self):
        self.seen: set[tuple[str, str]] = set()

    def claim(self, key: tuple[str, str]) -> bool:
        if key in self.seen:
            return False
        self.seen.add(key)
        return True
