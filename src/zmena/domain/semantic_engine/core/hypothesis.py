from zmena.domain.semantic_engine.fragments.fragment import Fragment
from zmena.domain.semantic_engine.kinds.rule import RuleKind


class Hypothesis:
    def __init__(self, kind: RuleKind, left: Fragment, right: Fragment) -> None:
        self.kind: RuleKind = kind
        self.left: Fragment = left
        self.right: Fragment = right

    def __repr__(self) -> str:
        return f"Hypothesis(kind={self.kind})"

    def key(self) -> tuple[Fragment, Fragment]:
        return self.left, self.right

    def neighbor(self, fragment: Fragment) -> Fragment:
        return self.right if fragment == self.left else self.left

    def has_same_name(self) -> bool:
        return self.left.same_name_as(self.right)

    def has_same_position(self) -> bool:
        return self.left.same_position_as(self.right)

    def has_same_signature(self) -> bool:
        return self.left.same_signature_as(self.right)

    def has_block_mismatch(self) -> bool:
        return self.left.same_name_but_different_block_as(self.right)
