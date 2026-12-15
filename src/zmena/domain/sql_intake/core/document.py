import sqlglot
from sqlglot import exp


class Document:
    def __init__(self, text: str) -> None:
        self.ast: list[exp.Expr | None] = sqlglot.parse(text)

    def tables(self) -> list[exp.Create]:
        return [
            statement
            for statement in self.ast
            if isinstance(statement, exp.Create)
            if statement.kind == "TABLE"
        ]
