class Snippet:
    def __init__(self, kind, text, start, end):
        self.kind = kind
        self.text = text
        self.start = start
        self.end = end

    def slice(self):
        return self.text[self.start:self.end]  # fmt: skip
