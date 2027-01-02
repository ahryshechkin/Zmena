from enum import StrEnum


class SnippetKind(StrEnum):
    INDEX = "index"
    TABLE = "table"
    VIEW = "view"
    UNDEFINED = "undefined"
