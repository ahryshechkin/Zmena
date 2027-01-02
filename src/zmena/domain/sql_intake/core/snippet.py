from zmena.domain.sql_intake.kinds.snippet import SnippetKind


class Snippet:
    def __init__(self, kind: SnippetKind, text: str, start: int, end: int) -> None:
        self.kind: SnippetKind = kind
        self.text: str = text
        self.start: int = start
        self.end: int = end

    def __repr__(self) -> str:
        return f"Snippet(kind={self.kind},text={len(self.text)})"

    def slice(self) -> str:
        return self.text[self.start:self.end]  # fmt: skip
