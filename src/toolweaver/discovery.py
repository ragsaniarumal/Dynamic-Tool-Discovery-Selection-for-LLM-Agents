import math
import re
from collections import Counter

from .catalog import ToolCatalog, ToolSpec

TOKEN_RE = re.compile(r"[a-zA-Z0-9_]+")


def _tokens(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


class DynamicToolDiscoverer:
    """Lightweight lexical tool router with schema-aware tie breaking.

    The implementation deliberately avoids an embedding dependency so the benchmark is
    deterministic and runnable offline. The interface can be replaced by a dense retriever.
    """

    def __init__(self, catalog: ToolCatalog):
        self.catalog = catalog
        docs = {t.name: _tokens(t.searchable_text) for t in catalog.all()}
        self._docs = docs
        n_docs = max(len(docs), 1)
        df = Counter(tok for toks in docs.values() for tok in set(toks))
        self._idf = {tok: math.log((n_docs + 1) / (freq + 1)) + 1.0 for tok, freq in df.items()}

    def score(self, query: str, tool: ToolSpec, state_keys: set[str] | None = None) -> float:
        q = Counter(_tokens(query))
        d = Counter(self._docs[tool.name])
        overlap = sum(q[t] * d[t] * self._idf.get(t, 1.0) for t in q if t in d)
        name_bonus = 2.5 if any(tok in tool.name.lower() for tok in q) else 0.0
        state_bonus = 0.0
        if state_keys:
            state_bonus = 0.25 * len(state_keys.intersection(tool.required))
        return overlap + name_bonus + state_bonus

    def discover(self, query: str, k: int = 5, state_keys: set[str] | None = None) -> list[ToolSpec]:
        ranked = sorted(
            self.catalog.all(),
            key=lambda t: (-self.score(query, t, state_keys), t.name),
        )
        return ranked[: max(1, min(k, len(ranked)))]
