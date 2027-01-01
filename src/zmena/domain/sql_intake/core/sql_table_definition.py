import sqlglot

from zmena.domain.sql_intake.core.column import Column


class SQLTableDefinition:
    def __init__(self, ddl):
        self.ddl = ddl

    def __repr__(self):
        return f"SQLTableDefinition(length={len(self.ddl)})"

    def name(self):
        ast = sqlglot.parse_one(self.ddl)
        table = ast.find(sqlglot.exp.Table)

        return table.name

    def columns(self):
        ast = sqlglot.parse_one(self.ddl)

        columns = [Column(column_def) for column_def in ast.find_all(sqlglot.exp.ColumnDef)]

        return [column.normalized_text() for column in columns]
