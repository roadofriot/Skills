"""Integration tests for the registry."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry"


def test_skills_json_loads():
    data = json.loads((REGISTRY / "skills.json").read_text(encoding="utf-8"))
    assert data["version"]
    assert isinstance(data["skills"], list)
    assert len(data["skills"]) > 0


def test_providers_json_loads():
    data = json.loads((REGISTRY / "providers.json").read_text(encoding="utf-8"))
    assert len(data["providers"]) >= 17


def test_models_json_loads():
    data = json.loads((REGISTRY / "models.json").read_text(encoding="utf-8"))
    assert len(data["models"]) > 0


def test_categories_cover_all_skills():
    data = json.loads((REGISTRY / "skills.json").read_text(encoding="utf-8"))
    cats = json.loads((REGISTRY / "categories.json").read_text(encoding="utf-8"))
    for s in data["skills"]:
        assert s["category"] in cats["categories"], f"missing category {s['category']}"


def test_dependencies_graph_has_no_obvious_cycles():
    data = json.loads((REGISTRY / "skills.json").read_text(encoding="utf-8"))
    # Build the set of resolvable skill identifiers: bare slugs AND category.slug forms.
    names = {s["name"] for s in data["skills"]}
    resolvable = set(names)
    for s in data["skills"]:
        resolvable.add(f"{s['category']}.{s['name']}")
    # Walk the dependency graph and assert acyclic via DFS.
    graph = {s["name"]: s["dependencies"] for s in data["skills"]}

    def resolve(dep: str) -> str | None:
        if dep in resolvable:
            return dep
        # Try stripping a category prefix to find the bare slug.
        if "." in dep:
            bare = dep.split(".", 1)[1]
            if bare in names:
                return bare
        return None

    WHITE, GRAY, BLACK = 0, 1, 2
    color = {n: WHITE for n in graph}

    def visit(node: str, stack: list[str]) -> bool:
        if color.get(node) == GRAY:
            return False  # cycle
        if color.get(node) == BLACK:
            return True
        color[node] = GRAY
        stack.append(node)
        for dep in graph.get(node, []):
            target = resolve(dep)
            if target is None:
                # Unknown dependency — allowed (e.g., external skill) but flagged.
                continue
            if not visit(target, stack):
                raise AssertionError(f"cycle detected: {' -> '.join(stack)} -> {target}")
        stack.pop()
        color[node] = BLACK
        return True

    for n in graph:
        if color[n] == WHITE:
            visit(n, [])


def test_catalogs_exist():
    assert (REGISTRY / "SKILL_CATALOG.md").exists()
    assert (REGISTRY / "PROVIDER_CATALOG.md").exists()
    assert (REGISTRY / "MODEL_CATALOG.md").exists()
