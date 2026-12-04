from zmena.domain.semantic_engine.kinds.opcode import OpcodeKind
from zmena.domain.semantic_engine.kinds.side import SideKind


class Fragment:
    def __init__(
        self,
        opcode: OpcodeKind,
        block: str | None,
        position: int | None,
        side: SideKind,
        name: str | None,
        data_type: str | None,
        nullable: bool,  # noqa: FBT001
    ) -> None:
        self.opcode: OpcodeKind = opcode
        self.block: str | None = block
        self.position: int | None = position
        self.side: SideKind = side
        self.name: str | None = name
        self.data_type: str | None = data_type
        self.nullable: bool = nullable

    def __repr__(self) -> str:
        return f"Fragment(opcode={self.opcode},name={self.name})"

    def same_name_as(self, other: Fragment) -> bool:
        return self.name == other.name

    def same_position_as(self, other: Fragment) -> bool:
        return self.position == other.position

    def same_signature_as(self, other: Fragment) -> bool:
        return (
            self.block == other.block
            and self.data_type == other.data_type
            and self.nullable == other.nullable
        )

    def same_name_but_different_block_as(self, other: Fragment) -> bool:
        return self.block != other.block and self.name == other.name

    def is_delete(self) -> bool:
        return self.opcode == OpcodeKind.DELETE and self.side == SideKind.LEFT

    def is_insert(self) -> bool:
        return self.opcode == OpcodeKind.INSERT and self.side == SideKind.RIGHT

    def is_replace(self) -> bool:
        return self.opcode == OpcodeKind.REPLACE
