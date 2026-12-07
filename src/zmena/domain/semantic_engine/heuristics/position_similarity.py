from zmena.domain.semantic_engine.core.evidence import Evidence
from zmena.domain.semantic_engine.core.hypothesis import Hypothesis
from zmena.domain.semantic_engine.heuristics.heuristic import Heuristic
from zmena.domain.semantic_engine.kinds.heuristic import HeuristicKind


class PositionSimilarityHeuristic(Heuristic):
    def __init__(self) -> None:
        super().__init__(HeuristicKind.POSITION_SIMILARITY)

    def evaluate(self, hypothesis: Hypothesis) -> list[Evidence]:
        if hypothesis.has_same_position():
            return [Evidence(hypothesis, 1.0, 0.6, self.kind)]
        return []
