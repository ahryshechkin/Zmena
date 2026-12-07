from zmena.domain.semantic_engine.heuristics.block_mismatch import BlockMismatchHeuristic
from zmena.domain.semantic_engine.heuristics.heuristic import Heuristic
from zmena.domain.semantic_engine.heuristics.name_similarity import NameSimilarityHeuristic
from zmena.domain.semantic_engine.heuristics.position_similarity import PositionSimilarityHeuristic
from zmena.domain.semantic_engine.heuristics.signature_similarity import (
    SignatureSimilarityHeuristic,
)
from zmena.domain.semantic_engine.kinds.preset import PresetKind
from zmena.domain.semantic_engine.presets.preset import Preset


class HeuristicPreset(Preset):
    def __init__(self) -> None:
        super().__init__(PresetKind.HEURISTICS)
        self.block_mismatch: Heuristic = BlockMismatchHeuristic()
        self.name_similarity: Heuristic = NameSimilarityHeuristic()
        self.position_similarity: Heuristic = PositionSimilarityHeuristic()
        self.signature_similarity: Heuristic = SignatureSimilarityHeuristic()

    def default(self) -> list[Heuristic]:
        return [
            self.block_mismatch,
            self.name_similarity,
            self.position_similarity,
            self.signature_similarity,
        ]
