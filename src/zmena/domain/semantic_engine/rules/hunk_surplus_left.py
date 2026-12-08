from zmena.domain.semantic_engine.core.fragment_bundle import FragmentBundle
from zmena.domain.semantic_engine.core.hypothesis import Hypothesis
from zmena.domain.semantic_engine.fragments.stub import StubFragment
from zmena.domain.semantic_engine.kinds.rule import RuleKind
from zmena.domain.semantic_engine.kinds.side import SideKind
from zmena.domain.semantic_engine.rules.rule import Rule


class HunkSurplusLeftRule(Rule):
    def __init__(self) -> None:
        super().__init__(RuleKind.HUNK_SURPLUS_LEFT)

    def generate(self, bundle: FragmentBundle) -> list[Hypothesis]:
        right_fragments_by_block = bundle.right_by_block()

        hypotheses = []
        for block, lefts in bundle.left_by_block().items():
            rights = right_fragments_by_block.get(block, [])

            if len(rights) >= len(lefts):
                continue

            if not all(fragment.is_replace() for fragment in lefts):
                continue

            if not all(fragment.is_replace() for fragment in rights):
                continue

            for fragment in lefts:
                stub_fragment = StubFragment(SideKind.RIGHT)
                hypothesis = Hypothesis(self.kind, fragment, stub_fragment)
                hypotheses.append(hypothesis)

        return hypotheses
