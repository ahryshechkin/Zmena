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
