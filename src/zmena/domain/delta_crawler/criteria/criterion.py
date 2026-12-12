from zmena.domain.delta_crawler.kinds.criterion import CriterionKind


class Criterion:
    def __init__(self, kind: CriterionKind) -> None:
        self.kind: CriterionKind = kind

    def __repr__(self) -> str:
        return f"Criterion(kind={self.kind})"
