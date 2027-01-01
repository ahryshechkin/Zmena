from sqlglot.expressions import ColumnDef  # noqa: TC002


class Column:
    def __init__(self, definition: ColumnDef) -> None:
        self.text: str = definition.sql()

    def __repr__(self) -> str:
        return f"Column(text={self.text})"

    def normalized(self) -> str:
        name, rest = self.text.split(maxsplit=1)
        return f"{name.lower()} {rest.upper()}"
