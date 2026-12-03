import asyncio

from waypoint.cache import Cache
from waypoint.catalog import Catalog


def test_fresh_read_after_write():
    async def run():
        class Database:
            async def fetch(self, key):
                return self.value

            async def replace(self, key, record):
                self.value = record

        database = Database()
        database.value = "old"
        catalog = Catalog(database, Cache())
        assert await catalog.read("blue") == "old"
        await catalog.write("blue", "new")
        assert await catalog.read("blue") == "new"

    asyncio.run(run())
