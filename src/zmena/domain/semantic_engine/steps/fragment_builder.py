from difflib import SequenceMatcher

from zmena.domain.semantic_engine.core.hunk import Hunk
from zmena.domain.semantic_engine.core.span import Span
from zmena.domain.semantic_engine.fragments.fragment import Fragment
from zmena.domain.semantic_engine.fragments.left import LeftFragment
from zmena.domain.semantic_engine.fragments.right import RightFragment
from zmena.domain.semantic_engine.kinds.opcode import OpcodeKind


class FragmentBuilder:
    def __init__(self) -> None:
        self.sm: SequenceMatcher = SequenceMatcher()

    def __repr__(self) -> str:
        return "FragmentBuilder"

    def build(self, before: list[str], after: list[str]) -> list[Fragment]:
        self.sm.set_seqs(before, after)

        fragments = []
        for opcode, slo, shi, tlo, thi in self.sm.get_opcodes():
            left = Span(before, slo, shi)
            right = Span(after, tlo, thi)
            hunk = Hunk(opcode, left, right)
            if opcode == OpcodeKind.REPLACE:
                for idx in range(hunk.height()):
                    if idx < hunk.left_range():
                        fragment = LeftFragment(idx, hunk)
                        fragments.append(fragment)
                    if idx < hunk.right_range():
                        fragment = RightFragment(idx, hunk)
                        fragments.append(fragment)
            elif opcode == OpcodeKind.INSERT:
                for idx in range(hunk.right_range()):
                    fragment = RightFragment(idx, hunk)
                    fragments.append(fragment)
            elif opcode == OpcodeKind.DELETE:
                for idx in range(hunk.left_range()):
                    fragment = LeftFragment(idx, hunk)
                    fragments.append(fragment)

        return fragments
