from zmena.domain.sql_intake.kinds.token import TokenKind


class Token:
    def __init__(self, kind: str | None, value: str, begin: int, stop: int) -> None:
        self.kind: TokenKind = TokenKind(kind)
        self.value: str = value
        self.begin: int = begin
        self.stop: int = stop

    def __repr__(self) -> str:
        return f"Token(kind={self.kind},value={self.value},begin={self.begin},stop={self.stop})"

    def start(self) -> int:
        return self.begin

    def end(self) -> int:
        return self.stop

    def is_word(self, value: str) -> bool:
        return self.kind == TokenKind.WORD and self.value.upper() == value

    def is_symbol(self, value: str) -> bool:
        return self.kind == TokenKind.SYMBOL and self.value == value
