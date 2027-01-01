import sqlglot

from zmena.domain.sql_intake.core.column import Column


class Table:
    def __init__(self, text):
        self.text = text

    def __repr__(self):
        return f"Table(text={len(self.text)})"

    def name(self):
        ast = sqlglot.parse_one(self.text)
        tab = ast.find(sqlglot.exp.Table)

        return tab.name

    def columns(self):
        ast = sqlglot.parse_one(self.text)
        cols = [Column(column_def) for column_def in ast.find_all(sqlglot.exp.ColumnDef)]

        return [col.normalized() for col in cols]
