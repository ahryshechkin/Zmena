from zmena.domain.semantic_engine.fragments.fragment import Fragment
from zmena.domain.semantic_engine.kinds.opcode import OpcodeKind
from zmena.domain.semantic_engine.kinds.side import SideKind


class StubFragment(Fragment):
    def __init__(self, side: SideKind) -> None:
        super().__init__(OpcodeKind.STUB, None, None, side, None, None, nullable=True)
