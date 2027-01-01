import unittest

from zmena.domain.sql_intake.core.table import Table


class TestTable(unittest.TestCase):
    def test_all_columns_in_order(self):
        table = Table("""
        CREATE TABLE tab_01 (
            col_01 INT NOT NULL,
            col_02 VARCHAR(50) NOT NULL,
            col_03 VARCHAR(200),
        );
        """)

        self.assertEqual(
            [
                "col_01 INT NOT NULL",
                "col_02 VARCHAR(50) NOT NULL",
                "col_03 VARCHAR(200)",
            ],
            table.columns(),
        )

    def test_empty_table(self):
        table = Table("""CREATE TABLE tab_01 ();""")
        self.assertEqual(table.columns(), [])

    def test_name(self):
        table = Table("""CREATE TABLE tab_01 ();""")
        self.assertEqual("tab_01", table.name())

    def test_one_line_definition(self):
        table = Table("""
        CREATE TABLE tab_01 (col_01 INT NOT NULL, col_02 VARCHAR(50) NOT NULL, col_03 VARCHAR(200));
        """)

        self.assertEqual(
            [
                "col_01 INT NOT NULL",
                "col_02 VARCHAR(50) NOT NULL",
                "col_03 VARCHAR(200)",
            ],
            table.columns(),
        )

    def test_repr_execution(self):
        table = Table("""CREATE TABLE tab_01 ();""")
        self.assertEqual("Table(text=23)", repr(table))

    def test_rough_unaligned_definition(self):
        table = Table("""
        CREATE TABLE tab_01 (
            col_01 INT        NOT NULL    ,
                             col_02 VARCHAR             ( 50) not     null,
        col_03 VARCHAR(200)
        );
        """)

        self.assertEqual(
            [
                "col_01 INT NOT NULL",
                "col_02 VARCHAR(50) NOT NULL",
                "col_03 VARCHAR(200)",
            ],
            table.columns(),
        )

    def test_single_column(self):
        table = Table("""
        CREATE TABLE tab_01 (
            col_01 INT NOT NULL
        );
        """)

        self.assertEqual(["col_01 INT NOT NULL"], table.columns())
