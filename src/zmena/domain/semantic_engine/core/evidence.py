from zmena.domain.semantic_engine.core.hypothesis import Hypothesis
from zmena.domain.semantic_engine.kinds.heuristic import HeuristicKind


class Evidence:
    def __init__(
        self, hypothesis: Hypothesis, signal: float, weight: float, reason: HeuristicKind
    ) -> None:
        self.hypothesis: Hypothesis = hypothesis
        self.signal: float = signal
        self.weight: float = weight
        self.reason: HeuristicKind = reason

    def __repr__(self) -> str:
        return f"Evidence(signal={self.signal},weight={self.weight},reason={self.reason})"

    def score(self) -> float:
        return self.signal * self.weight
