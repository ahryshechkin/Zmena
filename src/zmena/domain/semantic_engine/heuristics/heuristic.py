from zmena.domain.semantic_engine.kinds.heuristic import HeuristicKind


class Heuristic:
    def __init__(self, kind: HeuristicKind) -> None:
        self.kind: HeuristicKind = kind

    def __repr__(self) -> str:
        return f"Heuristic(kind={self.kind})"
