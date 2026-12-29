import re


class ColumnSpec:
    COLUMN = re.compile(
        r"""
            ^(?P<name>\w+)\s+
            (?P<data_type>\w+(?:\(\d+\))?)
            (?:\s+(?P<constraint>not\s+null))?
            (?:\s+null)?$
        """,
        re.IGNORECASE | re.VERBOSE,
    )

    def __init__(self, line: str) -> None:
        self.match: re.Match[str] | None = self.COLUMN.search(line)

    def __repr__(self) -> str:
        return f"ColumnSpec(line={self.match.string})"

    def name(self) -> str:
        return self.match.group("name")

    def data_type(self) -> str:
        return self.match.group("data_type")

    def nullable(self) -> bool:
        return not self.match.group("constraint")
