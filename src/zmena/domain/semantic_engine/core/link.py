from zmena.domain.semantic_engine.core.evidence import Evidence
from zmena.domain.semantic_engine.fragments.fragment import Fragment


class Link:
    def __init__(self, left: Fragment, right: Fragment) -> None:
        self.left: Fragment = left
        self.right: Fragment = right
        self.evidences: list[Evidence] = []

    def __repr__(self) -> str:
        return f"Link(score={self.score()},evidences={len(self.evidences)})"

    def __lt__(self, other: Link) -> bool:
        return self.score() < other.score()

    def fragments(self) -> tuple[Fragment, Fragment]:
        return self.left, self.right

    def score(self) -> float:
        return round(sum(evidence.score() for evidence in self.evidences), 1)

    def evidence_bundle(self) -> list[Evidence]:
        return self.evidences

    def add_evidence(self, evidence: Evidence) -> None:
        self.evidences.append(evidence)
