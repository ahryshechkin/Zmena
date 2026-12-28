import re
from dataclasses import dataclass


class ExtractionError(ValueError):
    pass


@dataclass(frozen=True)
class SqlFragment:
    text: str
    start: int
    end: int


UNSUPPORTED_SUFFIXES = {
    "AS",
    "USING",
    "WITH",
    "WITHOUT",
    "INHERITS",
    "PARTITION",
    "PARTITIONED",
    "CLUSTER",
    "CLUSTERED",
    "LOCATION",
    "TABLESPACE",
    "COMMENT",
    "OPTIONS",
    "TBLPROPERTIES",
    "STORED",
    "ROW",
    "ENGINE",
    "DEFAULT",
    "CHARACTER",
    "COLLATE",
    "ON",
}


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


class TableBounds:
    CREATE_TABLE_PREFIX = re.compile(r"CREATE\s+TABLE\b", re.IGNORECASE)

    def __init__(self, index, tokens):
        self.index = index
        self.tokens = tokens

    def is_start(self):
        token = self.tokens[self.index]

        if not token.is_word("CREATE"):
            return False

        keywords = []
        for candidate in self.tokens[self.index:self.index + 2]:  # fmt: skip
            if candidate.kind != "word":
                break
            keywords.append(candidate.value)

        return self.CREATE_TABLE_PREFIX.match(" ".join(keywords)) is not None

    def find_start(self):
        return self.tokens[self.index]

    def find_end(self):
        depth = 0

        for index in range(self.index + 1, len(self.tokens)):
            token = self.tokens[index]

            if depth == 0 and (token.is_word("CREATE") or token.is_symbol(";")):
                break

            if token.is_symbol("("):
                depth += 1
            elif token.is_symbol(")"):
                depth -= 1
                if depth == 0:
                    next_index = index + 1
                    if next_index < len(self.tokens) and self.tokens[next_index].is_symbol(";"):
                        return self.tokens[next_index]
                    return token

        raise ExtractionError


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
