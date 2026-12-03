class Span:
    def __init__(self, lines: list[str], low: int, high: int) -> None:
        self.lines: list[str] = lines
        self.low: int = low
        self.high: int = high

    def __repr__(self) -> str:
        return f"Span(lines={len(self.lines)},low={self.low},high={self.high})"

    def fingerprint(self) -> str:
        return f"{str(self.low).zfill(2)}{str(self.high).zfill(2)}"

    def line(self, offset: int) -> str:
        return self.lines[self.low + offset]

    def lineno(self, offset: int) -> int:
        return self.low + offset

    def range(self) -> int:
        return self.high - self.low
