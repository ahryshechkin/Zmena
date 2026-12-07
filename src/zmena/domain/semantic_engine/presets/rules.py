from zmena.domain.semantic_engine.kinds.preset import PresetKind
from zmena.domain.semantic_engine.presets.preset import Preset
from zmena.domain.semantic_engine.rules.delete import DeleteRule
from zmena.domain.semantic_engine.rules.hunk_surplus_left import HunkSurplusLeftRule
from zmena.domain.semantic_engine.rules.hunk_surplus_right import HunkSurplusRightRule
from zmena.domain.semantic_engine.rules.insert import InsertRule
from zmena.domain.semantic_engine.rules.name import NameRule
from zmena.domain.semantic_engine.rules.position import PositionRule
from zmena.domain.semantic_engine.rules.rule import Rule
from zmena.domain.semantic_engine.rules.signature import SignatureRule


class RulePreset(Preset):
    def __init__(self) -> None:
        super().__init__(PresetKind.RULES)
        self.delete: Rule = DeleteRule()
        self.hunk_surplus_left: Rule = HunkSurplusLeftRule()
        self.hunk_surplus_right: Rule = HunkSurplusRightRule()
        self.insert: Rule = InsertRule()
        self.name: Rule = NameRule()
        self.position: Rule = PositionRule()
        self.signature: Rule = SignatureRule()

    def default(self) -> list[Rule]:
        return [
            self.delete,
            self.hunk_surplus_left,
            self.hunk_surplus_right,
            self.insert,
            self.name,
            self.position,
            self.signature,
        ]
