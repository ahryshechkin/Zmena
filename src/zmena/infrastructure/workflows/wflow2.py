import re
from dataclasses import dataclass


class ExtractionError(ValueError):
    pass


@dataclass(frozen=True)
class SqlFragment:
    text: str
    start: int
    end: int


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

CREATE_TABLE_PREFIX = re.compile(
    r"CREATE\s+(?:(?:GLOBAL|LOCAL)\s+)?"
    r"(?:(?:TEMP|TEMPORARY|UNLOGGED)\s+)?TABLE\b",
    re.IGNORECASE,
)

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
    def __init__(self, kind, value, start, end):
        self.kind = kind
        self.value = value
        self.start = start
        self.end = end

    def is_word(self, value):
        return self.kind == "word" and self.value.upper() == value

    def is_symbol(self, value):
        return self.kind == "symbol" and self.value == value


class TokenBundle:
    def __init__(self, text):
        self.text = text

    def tokens(self):
        return [
            Token(match.lastgroup, match.group(), match.start(), match.end())
            for match in TOKEN_PATTERN.finditer(self.text)
            if match.lastgroup not in {"space", "comment"}
        ]


class Document:
    def __init__(self, text):
        self.text = text

    def tables(self):
        fragments = []
        index = 0

        bundle = TokenBundle(self.text)
        tokens = bundle.tokens()
        while index < len(tokens):
            token = tokens[index]

            if not self.is_start(tokens, index):
                index += 1
                continue

            closing_index = self.find_closing_parenthesis(tokens, index)
            next_index = closing_index + 1
            end = tokens[closing_index].end

            if next_index < len(tokens):
                following = tokens[next_index]

                if following.kind == "word" and following.value.upper() in UNSUPPORTED_SUFFIXES:
                    raise ExtractionError

                if following.is_symbol(";"):
                    end = following.end
                    next_index += 1

            fragments.append(
                SqlFragment(
                    text=self.text[token.start : end],
                    start=token.start,
                    end=end,
                )
            )
            index = next_index

        return fragments

    def is_start(self, tokens, index):
        token = tokens[index]

        if not token.is_word("CREATE"):
            return False

        line_start = self.text.rfind("\n", 0, token.start) + 1
        if self.text[line_start : token.start].strip():
            return False

        words = []
        for candidate in tokens[index : index + 5]:
            if candidate.kind != "word":
                break
            words.append(candidate.value)

        return CREATE_TABLE_PREFIX.match(" ".join(words)) is not None

    def find_closing_parenthesis(self, tokens, start):
        depth = 0

        for index in range(start + 1, len(tokens)):
            token = tokens[index]

            if depth == 0:
                if token.is_symbol(";"):
                    break
                if token.is_word("CREATE") or token.is_word("ALTER"):
                    break

            if token.is_symbol("("):
                depth += 1
            elif token.is_symbol(")"):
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
