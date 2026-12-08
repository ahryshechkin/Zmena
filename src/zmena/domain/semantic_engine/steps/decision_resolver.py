from zmena.domain.semantic_engine.core.component import Component
from zmena.domain.semantic_engine.core.decision import Decision
from zmena.domain.semantic_engine.core.refinement import Refinement
from zmena.domain.semantic_engine.presets.lenses import LensPreset
from zmena.domain.semantic_engine.presets.preset import Preset


class DecisionResolver:
    def __init__(self, components: list[Component]) -> None:
        self.components: list[Component] = components
        self.preset: Preset = LensPreset()

    def __repr__(self) -> str:
        return f"DecisionResolver(components={len(self.components)})"

    def resolve(self) -> list[Decision]:
        refinement = Refinement(self.preset.default())

        decisions = []
        for component in self.components:
            locally_accessed = component.assess()
            globally_reassessed = refinement.reassess(locally_accessed)
            decision = Decision(globally_reassessed)
            decisions.append(decision)

        return decisions
