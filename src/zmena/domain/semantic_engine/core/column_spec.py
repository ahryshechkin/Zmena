import re


class ColumnSpec:
    PATTERN = re.compile(
        r"^(?P<name>\w+)\s+"
        r"(?P<data_type>\w+(?:\(\d+\))?)"
        r"(?:\s+(?P<constraint>not\s+null))?"
        r"(?:\s+null)?$",
        re.IGNORECASE,
    )

    def __init__(self, line: str) -> None:
        self.match: re.Match[str] | None = self.PATTERN.search(line)

    def __repr__(self) -> str:
        return f"ColumnSpec(line={self.match.string})"

    def name(self) -> str:
        return self.match.group("name")

    def data_type(self) -> str:
        return self.match.group("data_type")

    def nullable(self) -> bool:
        return not self.match.group("constraint")
