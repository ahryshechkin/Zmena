import re

from zmena.domain.sql_intake.core.token import Token
from zmena.domain.sql_intake.exceptions.extraction_error import ExtractionError
from zmena.domain.sql_intake.kinds.token import TokenKind


class TableBounds:
    CREATE_TABLE_PREFIX = re.compile(r"""CREATE\s+TABLE\b""", re.IGNORECASE)

    def __init__(self, index: int, tokens: list[Token]) -> None:
        self.index: int = index
        self.tokens: list[Token] = tokens

    def __repr__(self) -> str:
        return f"TableBounds(index={self.index},tokens={len(self.tokens)})"

    def is_start(self) -> bool:
        token = self.tokens[self.index]

        if not token.is_word("CREATE"):
            return False

        keywords = []
        for candidate in self.tokens[self.index:self.index + 2]:  # fmt: skip
            if candidate.kind != TokenKind.WORD:
                break
            keywords.append(candidate.value)

        return self.CREATE_TABLE_PREFIX.match(" ".join(keywords)) is not None

    def find_start(self) -> Token:
        return self.tokens[self.index]

    def find_end(self) -> Token:
        depth = 0

        for index in range(self.index + 1, len(self.tokens)):
            token = self.tokens[index]

            if depth == 0 and (token.is_word("CREATE") or token.is_symbol(";")):
                break

            if token.is_symbol("("):
                depth += 1
            elif token.is_symbol(")"):
                depth -= 1
                if depth == 0:
                    next_index = index + 1
                    if next_index < len(self.tokens) and self.tokens[next_index].is_symbol(";"):
                        return self.tokens[next_index]
                    return token

        raise ExtractionError
