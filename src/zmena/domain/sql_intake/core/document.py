import sqlglot


class Document:
    def __init__(self, text):
        self.ast = sqlglot.parse(text)

    def test(self):
        for statement in self.ast:
            if statement is None:
                continue

            for create in statement.find_all(sqlglot.exp.Create):
                print("Тип объекта:", create.args.get("kind"))
                print("Объект:", create.this.sql())
