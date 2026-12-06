from zmena.domain.semantic_engine.fragments.fragment import Fragment
from zmena.domain.semantic_engine.kinds.side import SideKind


class FragmentBundle:
    def __init__(self, fragments: list[Fragment]) -> None:
        self.fragments: list[Fragment] = fragments

    def __repr__(self) -> str:
        return f"FragmentBundle(fragments={len(self.fragments)})"

    def left(self) -> list[Fragment]:
        return [f for f in self.fragments if f.side == SideKind.LEFT]

    def right(self) -> list[Fragment]:
        return [f for f in self.fragments if f.side == SideKind.RIGHT]

    def left_by_block(self) -> dict[str, list[Fragment]]:
        fragments = {}
        for fragment in self.left():
            fragments.setdefault(fragment.block, []).append(fragment)

        return fragments

    def right_by_block(self) -> dict[str, list[Fragment]]:
        fragments = {}
        for fragment in self.right():
            fragments.setdefault(fragment.block, []).append(fragment)

        return fragments
