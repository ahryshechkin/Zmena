from zmena.domain.semantic_engine.core.span import Span
from zmena.domain.semantic_engine.kinds.opcode import OpcodeKind


class Hunk:
    def __init__(self, opcode: str, left: Span, right: Span) -> None:
        self.opcode: OpcodeKind = OpcodeKind(opcode)
        self.left: Span = left
        self.right: Span = right

    def __repr__(self) -> str:
        return f"Hunk(opcode={self.opcode})"

    def kind(self) -> OpcodeKind:
        return self.opcode

    def fingerprint(self) -> str:
        return f"{self.left.fingerprint()}{self.right.fingerprint()}"

    def left_line(self, offset: int) -> str:
        if offset < self.left_range():
            return self.left.line(offset)
        return ""

    def left_lineno(self, offset: int) -> int | None:
        if offset < self.left_range():
            return self.left.lineno(offset + 1)
        return None

    def left_range(self) -> int:
        return self.left.range()

    def right_line(self, offset: int) -> str:
        if offset < self.right_range():
            return self.right.line(offset)
        return ""

    def right_lineno(self, offset: int) -> int | None:
        if offset < self.right_range():
            return self.right.lineno(offset + 1)
        return None

    def right_range(self) -> int:
        return self.right.range()

    def height(self) -> int:
        return max(self.left.range(), self.right.range())
