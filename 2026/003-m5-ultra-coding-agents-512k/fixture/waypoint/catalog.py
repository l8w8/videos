class Catalog:
    def __init__(self, database, cache):
        self.database = database
        self.cache = cache

    async def read(self, key):
        cached = self.cache.read(key)
        if cached is not None:
            return cached
        record = await self.database.fetch(key)
        if record is not None:
            self.cache.store(key, record)
        return record

    async def write(self, key, record):
        await self.database.replace(key, record)
        self.cache.invalidate(key)
