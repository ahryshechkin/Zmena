from zmena.domain.semantic_engine.core.hypothesis import Hypothesis
from zmena.domain.semantic_engine.kinds.heuristic import HeuristicKind
from zmena.domain.semantic_engine.kinds.lens import LensKind


class Evidence:
    def __init__(
        self,
        hypothesis: Hypothesis | None,
        signal: float,
        weight: float,
        reason: HeuristicKind | LensKind,
    ) -> None:
        self.hypothesis: Hypothesis | None = hypothesis
        self.signal: float = signal
        self.weight: float = weight
        self.reason: HeuristicKind | LensKind = reason

    def __repr__(self) -> str:
        return f"Evidence(signal={self.signal},weight={self.weight},reason={self.reason})"

    def score(self) -> float:
        return self.signal * self.weight
