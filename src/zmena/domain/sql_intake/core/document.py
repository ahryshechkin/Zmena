import sqlglot
from sqlglot import exp


class Document:
    def __init__(self, text):
        self.ast = sqlglot.parse(text)

    def tables(self) -> list[exp.Create]:
        return [
            statement
            for statement in self.ast
            if isinstance(statement, exp.Create)
            if statement.kind == "TABLE"
        ]
