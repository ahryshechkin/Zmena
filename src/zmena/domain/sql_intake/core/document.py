from zmena.domain.sql_intake.bounds.table import TableBounds
from zmena.domain.sql_intake.core.snippet import Snippet
from zmena.domain.sql_intake.core.token_bundle import TokenBundle
from zmena.domain.sql_intake.kinds.snippet import SnippetKind


class Document:
    def __init__(self, text: str) -> None:
        self.text: str = text

    def __repr__(self) -> str:
        return f"Document(text={len(self.text)})"

    def tables(self) -> list[Snippet]:
        tables = []

        bundle = TokenBundle(self.text)
        tokens = bundle.tokens()

        index = 0
        while index < len(tokens):
            bounds = TableBounds(index, tokens)

            if not bounds.is_start():
                index += 1
                continue

            stoken = bounds.find_start()
            etoken = bounds.find_end()
            tables.append(Snippet(SnippetKind.TABLE, self.text, stoken.start(), etoken.end()))

            index = tokens.index(etoken)

        return tables
