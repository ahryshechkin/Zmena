import sqlglot
from sqlglot import exp

from zmena.domain.sql_intake.kinds.sql_object import SQLObjectKind


class Document:
    def __init__(self, text: str) -> None:
        self.ast: list[exp.Expr | None] = sqlglot.parse(text)

    def alters(self) -> list[exp.Alter]:
        return [statement for statement in self.ast if isinstance(statement, exp.Alter)]

    def indices(self) -> list[exp.Create]:
        return [
            statement
            for statement in self.ast
            if isinstance(statement, exp.Create)
            if statement.kind == SQLObjectKind.INDEX
        ]

    def tables(self) -> list[exp.Create]:
        return [
            statement
            for statement in self.ast
            if isinstance(statement, exp.Create)
            if statement.kind == SQLObjectKind.TABLE
        ]

    def views(self) -> list[exp.Create]:
        return [
            statement
            for statement in self.ast
            if isinstance(statement, exp.Create)
            if statement.kind == SQLObjectKind.VIEW
        ]

    def summary(self) -> dict[str, int]:
        return {
            "alters": len(self.alters()),
            "indices": len(self.indices()),
            "tables": len(self.tables()),
            "views": len(self.views()),
        }
