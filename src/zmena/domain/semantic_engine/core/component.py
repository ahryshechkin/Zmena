from zmena.domain.semantic_engine.core.hypothesis import Hypothesis
from zmena.domain.semantic_engine.core.link import Link
from zmena.domain.semantic_engine.fragments.fragment import Fragment
from zmena.domain.semantic_engine.heuristics.heuristic import Heuristic


class Component:
    def __init__(self, heuristics: list[Heuristic]) -> None:
        self.heuristics: list[Heuristic] = heuristics
        self.fragments: set[Fragment] = set()
        self.hypotheses: set[Hypothesis] = set()

    def __repr__(self) -> str:
        return f"Component(fragments={len(self.fragments)},hypotheses={len(self.hypotheses)})"

    def add(self, hypothesis: Hypothesis) -> None:
        left, right = hypothesis.key()
        self.fragments.add(left)
        self.fragments.add(right)
        self.hypotheses.add(hypothesis)

    def assess(self) -> list[Link]:
        seen_keys = set()
        links = []

        for hypothesis in self.hypotheses:
            key = hypothesis.key()
            if key in seen_keys:
                continue

            link = Link(*key)
            for heuristic in self.heuristics:
                for evidence in heuristic.evaluate(hypothesis):
                    link.add_evidence(evidence)

            seen_keys.add(key)
            links.append(link)

        return links
