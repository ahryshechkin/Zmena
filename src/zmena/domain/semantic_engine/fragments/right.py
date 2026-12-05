from zmena.domain.semantic_engine.core.column_spec import ColumnSpec
from zmena.domain.semantic_engine.core.hunk import Hunk
from zmena.domain.semantic_engine.fragments.fragment import Fragment
from zmena.domain.semantic_engine.kinds.side import SideKind


class RightFragment(Fragment):
    def __init__(self, offset: int, hunk: Hunk) -> None:
        column_spec = ColumnSpec(hunk.right_line(offset))
        super().__init__(
            hunk.kind(),
            hunk.fingerprint(),
            hunk.right_lineno(offset),
            SideKind.RIGHT,
            column_spec.name(),
            column_spec.data_type(),
            column_spec.nullable(),
        )
