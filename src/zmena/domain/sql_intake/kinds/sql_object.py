from enum import StrEnum


class SQLObjectKind(StrEnum):
    INDEX = "INDEX"
    TABLE = "TABLE"
    VIEW = "VIEW"
    UNDEFINED = "undefined"
