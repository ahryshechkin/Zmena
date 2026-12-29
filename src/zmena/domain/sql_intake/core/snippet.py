class Snippet:
    def __init__(self, text, start, end):
        self.text = text
        self.start = start
        self.end = end

    def slice(self):
        return self.text[self.start:self.end]  # fmt: skip
