import re
from dataclasses import dataclass

from zmena.domain.sql_intake.bounds.table import TableBounds


@dataclass(frozen=True)
class SqlFragment:
    text: str
    start: int
    end: int


class Token:
    def __init__(self, kind, value, begin, stop):
        self.kind = kind
        self.value = value
        self.begin = begin
        self.stop = stop

    def __repr__(self) -> str:
        return f"Token(kind={self.kind},value={self.value},begin={self.begin},stop={self.stop})"

    def start(self):
        return self.begin

    def end(self):
        return self.stop

    def is_word(self, value):
        return self.kind == "word" and self.value.upper() == value

    def is_symbol(self, value):
        return self.kind == "symbol" and self.value == value


class TokenBundle:
    TOKEN_PATTERN = re.compile(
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

    def __init__(self, text):
        self.text = text

    def tokens(self):
        return [
            Token(match.lastgroup, match.group(), match.start(), match.end())
            for match in self.TOKEN_PATTERN.finditer(self.text)
            if match.lastgroup not in {"space", "comment"}
        ]


class Document:
    def __init__(self, text):
        self.text = text

    def tables(self):
        tables = []

        bundle = TokenBundle(self.text)
        tokens = bundle.tokens()

        index = 0
        while index < len(tokens):
            bounds = TableBounds(index, tokens)

            if not bounds.is_start():
                index += 1
                continue

            stoken = bounds.find_start()
            etoken = bounds.find_end()
            tables.append(
                SqlFragment(
                    text=self.text[stoken.start():etoken.end()],
                    start=stoken.start(),
                    end=etoken.end(),
                )
            )  # fmt: skip

            index = tokens.index(etoken)

        return tables


text = """
print("before")

CREATE TABLE public.events (
    id BIGINT NOT NULL,
    amount NUMERIC(18, 2),
    note TEXT DEFAULT ')'
);

print("after")

CREATE INDEX events_id_idx ON public.events (id)
"""

document = Document(text)
r = document.tables()
print(r)
