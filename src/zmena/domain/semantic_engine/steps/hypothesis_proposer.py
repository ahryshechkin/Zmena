from zmena.domain.semantic_engine.core.fragment_bundle import FragmentBundle
from zmena.domain.semantic_engine.core.hypothesis import Hypothesis
from zmena.domain.semantic_engine.presets.preset import Preset
from zmena.domain.semantic_engine.presets.rules import RulePreset


class HypothesisProposer:
    def __init__(self, bundle: FragmentBundle) -> None:
        self.bundle: FragmentBundle = bundle
        self.preset: Preset = RulePreset()

    def __repr__(self) -> str:
        return "HypothesisProposer(preset=rules)"

    def propose(self) -> list[Hypothesis]:
        hypotheses = []
        for rule in self.preset.default():
            hypotheses.extend(rule.generate(self.bundle))

        return hypotheses
