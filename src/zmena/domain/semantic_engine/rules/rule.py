from zmena.domain.semantic_engine.kinds.rule import RuleKind


class Rule:
    def __init__(self, kind: RuleKind) -> None:
        self.kind: RuleKind = kind

    def __repr__(self) -> str:
        return f"Rule(kind={self.kind})"
