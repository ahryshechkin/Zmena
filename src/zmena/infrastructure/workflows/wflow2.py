import re
from dataclasses import dataclass


class ExtractionError(ValueError):
    pass


@dataclass(frozen=True)
class SqlFragment:
    text: str
    start: int
    end: int


@dataclass(frozen=True)
class Token:
    kind: str
    value: str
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
      (?P<dollar>
          (?P<delimiter>\$(?:[A-Za-z_][A-Za-z_0-9]*)?\$)
          [\s\S]*?
          (?P=delimiter)
      ) |
      (?P<word>[A-Za-z_][A-Za-z_0-9$]*) |
      (?P<symbol>[^\s]) |
    """,
    re.VERBOSE,
)

CREATE_TABLE_PREFIX = re.compile(
    r"CREATE\s+(?:(?:GLOBAL|LOCAL)\s+)?"
    r"(?:(?:TEMP|TEMPORARY|UNLOGGED)\s+)?TABLE\b",
    re.IGNORECASE,
)

# Это защитный список распространённых продолжений,
# не полная грамматика всех SQL-диалектов.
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


def tokenize(text: str) -> list[Token]:
    return [
        Token(
            kind=match.lastgroup,
            value=match.group(),
            start=match.start(),
            end=match.end(),
        )
        for match in TOKEN_PATTERN.finditer(text)
        if match.lastgroup not in {"space", "comment"}
    ]


def is_word(token: Token, value: str) -> bool:
    return token.kind == "word" and token.value.upper() == value


def is_symbol(token: Token, value: str) -> bool:
    return token.kind == "symbol" and token.value == value


class CreateTableExtractor:
    def extract(self, text: str) -> list[SqlFragment]:
        tokens = tokenize(text)
        fragments: list[SqlFragment] = []
        index = 0

        while index < len(tokens):
            token = tokens[index]

            if not self._is_start(text, tokens, index):
                index += 1
                continue

            closing_index = self._find_closing_parenthesis(tokens, index)
            next_index = closing_index + 1
            end = tokens[closing_index].end

            if next_index < len(tokens):
                following = tokens[next_index]

                if following.kind == "word" and following.value.upper() in UNSUPPORTED_SUFFIXES:
                    raise ExtractionError

                if is_symbol(following, ";"):
                    end = following.end
                    next_index += 1

            fragments.append(
                SqlFragment(
                    text=text[token.start : end],
                    start=token.start,
                    end=end,
                )
            )
            index = next_index

        return fragments

    @staticmethod
    def _is_start(
        text: str,
        tokens: list[Token],
        index: int,
    ) -> bool:
        token = tokens[index]

        if not is_word(token, "CREATE"):
            return False

        line_start = text.rfind("\n", 0, token.start) + 1
        if text[line_start : token.start].strip():
            return False

        # Между ключевыми словами допускаются SQL-комментарии:
        # проверяем последовательность значимых токенов.
        words = []
        for candidate in tokens[index : index + 5]:
            if candidate.kind != "word":
                break
            words.append(candidate.value)

        return CREATE_TABLE_PREFIX.match(" ".join(words)) is not None

    @staticmethod
    def _find_closing_parenthesis(
        tokens: list[Token],
        start: int,
    ) -> int:
        depth = 0

        for index in range(start + 1, len(tokens)):
            token = tokens[index]

            if depth == 0:
                if is_word(token, "AS"):
                    raise ExtractionError

                if is_symbol(token, ";"):
                    break

                if is_word(token, "CREATE") or is_word(token, "ALTER"):
                    break

            if is_symbol(token, "("):
                depth += 1
            elif is_symbol(token, ")"):
                depth -= 1
                if depth == 0:
                    return index

        raise ExtractionError


document = """
print("before")

CREATE TABLE public.events (
    id BIGINT NOT NULL,
    amount NUMERIC(18, 2),
    note TEXT DEFAULT ')'
)

print("after")

CREATE INDEX events_id_idx ON public.events (id)
"""

r = CreateTableExtractor().extract(document)
print(r)
