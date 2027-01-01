import unittest
from unittest.mock import Mock

from zmena.domain.sql_intake.core.column import Column


class TestColumn(unittest.TestCase):
    def setUp(self):
        self.column_def = Mock()
        self.expected = "col_01 INT NOT NULL"

    def test_normalized_lowercase(self):
        self.column_def.sql.return_value = "col_01 int not null"

        column = Column(self.column_def)
        actual = column.normalized()

        self.assertEqual(self.expected, actual)

    def test_normalized_mixed(self):
        self.column_def.sql.return_value = "COL_01 int NoT nuLL"

        column = Column(self.column_def)
        actual = column.normalized()

        self.assertEqual(self.expected, actual)

    def test_normalized_uppercase(self):
        self.column_def.sql.return_value = "COL_01 INT NOT NULL"

        column = Column(self.column_def)
        actual = column.normalized()

        self.assertEqual(self.expected, actual)

    def test_repr_execution(self):
        self.column_def.sql.return_value = self.expected

        column = Column(self.column_def)

        self.assertEqual("Column(text=col_01 INT NOT NULL)", repr(column))
