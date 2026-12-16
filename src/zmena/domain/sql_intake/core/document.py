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

    def views(self) -> list[exp.Create]:
        return [
            statement
            for statement in self.ast
            if isinstance(statement, exp.Create)
            if statement.kind == "VIEW"
        ]

    def indices(self) -> list[exp.Create]:
        return [
            statement
            for statement in self.ast
            if isinstance(statement, exp.Create)
            if statement.kind == "INDEX"
        ]

    def alters(self) -> list[exp.Alter]:
        return [statement for statement in self.ast if isinstance(statement, exp.Alter)]

    def summary(self) -> dict[str, int]:
        return {
            "tables": len(self.tables()),
            "views": len(self.views()),
            "indices": len(self.indices()),
            "alters": len(self.alters()),
        }
