import re

from zmena.domain.sql_intake.core.token import Token
from zmena.domain.sql_intake.kinds.token import TokenKind


class TokenBundle:
    TOKEN = re.compile(
        r"""
            (?P<space>\s+) |
            (?P<comment>--[^\n]*|\#[^\n]*|/\*[\s\S]*?\*/) |
            (?P<triple>\"\"\"[\s\S]*?\"\"\"|'''[\s\S]*?''') |
            (?P<single>'(?:''|\\[\s\S]|[^'\\])*') |
            (?P<double>"(?:""|\\[\s\S]|[^"\\])*") |
            (?P<backtick>`(?:``|[^`])*`) |
            (?P<word>[A-Za-z_][A-Za-z_0-9$]*) |
            (?P<symbol>\S) |
        """,
        re.VERBOSE,
    )

    def __init__(self, text: str) -> None:
        self.text: str = text

    def __repr__(self) -> str:
        return f"TokenBundle(text={len(self.text)})"

    def tokens(self) -> list[Token]:
        return [
            Token(match.lastgroup, match.group(), match.start(), match.end())
            for match in self.TOKEN.finditer(self.text)
            if match.lastgroup not in {TokenKind.COMMENT, TokenKind.SPACE}
        ]
