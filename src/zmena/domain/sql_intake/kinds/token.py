from enum import StrEnum


class TokenKind(StrEnum):
    BACKTICK = "backtick"
    COMMENT = "comment"
    DOUBLE = "double"
    SINGLE = "single"
    SPACE = "space"
    SYMBOL = "symbol"
    TRIPLE = "triple"
    WORD = "word"
    UNDEFINED = "undefined"
