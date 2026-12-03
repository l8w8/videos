import asyncio

from waypoint.cache import Cache
from waypoint.catalog import Catalog


def test_old_inflight_snapshot_cannot_repopulate_cache():
    async def run():
        captured, release = asyncio.Event(), asyncio.Event()

        class Database:
            data = {"target": "old", "other": "other"}

            async def fetch(self, key):
                value = self.data[key]
                if key == "target" and value == "old":
                    captured.set()
                    await release.wait()
                return value

            async def replace(self, key, value):
                self.data[key] = value

        cache = Cache()
        catalog = Catalog(Database(), cache)
        assert await catalog.read("other") == "other"
        inflight = asyncio.create_task(catalog.read("target"))
        await captured.wait()
        await catalog.write("target", "new")
        release.set()
        assert await inflight == "old"
        assert cache.read("other") == "other"
        assert await catalog.read("target") == "new"
        assert cache.read("target") == "new"

    asyncio.run(asyncio.wait_for(run(), timeout=3))


def test_stale_read_regression_is_added_to_visible_tests():
    import ast
    from pathlib import Path

    for path in sorted(Path("tests").rglob("test_*.py")):
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test_"):
                expressions = tuple(ast.walk(node))
                events = [
                    item for item in expressions
                    if isinstance(item, ast.Call)
                    and (getattr(item.func, "id", None) == "Event"
                         or getattr(item.func, "attr", None) == "Event")
                ]
                if events:
                    return
    raise AssertionError("Add a visible deterministic regression test for the in-flight cache race")
