class Column:
    def __init__(self, definition):
        self.text = definition.sql()

    def __repr__(self):
        return f"Column(text={self.text})"

    def normalized_text(self):
        name, rest = self.text.split(maxsplit=1)
        return f"{name.lower()} {rest.upper()}"
