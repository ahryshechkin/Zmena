class TagHeader:
    def __init__(self, line: str) -> None:
        self.line: str = line

    def __repr__(self) -> str:
        return f"TagHeader(line={self.line})"

    def name(self) -> str:
        return self.line.strip().split(maxsplit=1)[0]

    def summary(self) -> str:
        return self.line.strip().split(maxsplit=1)[1]
