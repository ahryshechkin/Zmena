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
    CREATE_TABLE_PREFIX = re.compile(r"CREATE\s+TABLE\b", re.IGNORECASE)

    def __init__(self, kind, value, start, end):
        self.kind = kind
        self.value = value
        self.start = start
        self.end = end

    def is_word(self, value):
        return self.kind == "word" and self.value.upper() == value

    def is_symbol(self, value):
        return self.kind == "symbol" and self.value == value

    def is_table_begin(self, tokens):
        if not self.is_word("CREATE"):
            return False

        index = tokens.index(self)
        words = []
        for token in tokens[index:index + 2]:  # fmt: skip
            if token.kind != "word":
                break
            words.append(token.value)

        return self.CREATE_TABLE_PREFIX.match(" ".join(words)) is not None

    def find_table_end(self, tokens):
        depth = 0
        start = tokens.index(self) + 1
        for index, token in enumerate(tokens[start:], start=start):
            if depth == 0 and (token.is_word("CREATE") or token.is_symbol(";")):
                break
            if token.is_symbol("("):
                depth += 1
            if token.is_symbol(")"):
                depth -= 1
                if depth == 0:
                    return index, token

        raise ExtractionError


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
    CREATE_TABLE_PREFIX = re.compile(r"CREATE\s+TABLE\b", re.IGNORECASE)

    def __init__(self, text):
        self.text = text

    def tables(self):
        tables = []

        bundle = TokenBundle(self.text)
        tokens = bundle.tokens()

        index = 0
        while index < len(tokens):
            token = tokens[index]

            if not self.is_start(index, tokens):
                index += 1
                continue

            token.find_table_end(tokens)

            closing_index = self.find_closing_parenthesis(index, tokens)
            next_index = closing_index + 1
            end = tokens[closing_index].end

            if next_index < len(tokens):
                following = tokens[next_index]
                if following.is_symbol(";"):
                    end = following.end
                    next_index += 1

            tables.append(
                SqlFragment(
                    text=self.text[token.start : end],
                    start=token.start,
                    end=end,
                )
            )
            index = next_index

        return tables

    def is_start(self, index, tokens):
        token = tokens[index]

        if not token.is_word("CREATE"):
            return False

        line_start = self.text.rfind("\n", 0, token.start) + 1
        if self.text[line_start : token.start].strip():
            return False

        words = []
        for candidate in tokens[index : index + 2]:
            if candidate.kind != "word":
                break
            words.append(candidate.value)

        return self.CREATE_TABLE_PREFIX.match(" ".join(words)) is not None

    def find_closing_parenthesis(self, start, tokens):
        depth = 0

        for index in range(start + 1, len(tokens)):
            token = tokens[index]

            if depth == 0 and (token.is_word("CREATE") or token.is_symbol(";")):
                break
            if token.is_symbol("("):
                depth += 1
            if token.is_symbol(")"):
                depth -= 1
                if depth == 0:
                    return index

        raise ExtractionError


text = """
print("before")

CREATE TABLE public.events (
    id BIGINT NOT NULL,
    amount NUMERIC(18, 2),
    note TEXT DEFAULT ')'
)

print("after")

CREATE INDEX events_id_idx ON public.events (id)
"""

document = Document(text)
r = document.tables()
print(r)
