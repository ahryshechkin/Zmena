from zmena.domain.semantic_engine.core.context import Context
from zmena.domain.semantic_engine.core.link import Link
from zmena.domain.semantic_engine.lenses.lens import Lens


class Refinement:
    def __init__(self, lenses: list[Lens]) -> None:
        self.lenses: list[Lens] = lenses

    def __repr__(self) -> str:
        return f"Refinement(lenses={len(self.lenses)})"

    def reassess(self, links: list[Link]) -> list[Link]:
        context = Context(links)

        working_links = context.cloned_links()
        for link in working_links:
            for lens in self.lenses:
                for evidence in lens.evaluate(link, context):
                    link.add_evidence(evidence)

        return working_links
