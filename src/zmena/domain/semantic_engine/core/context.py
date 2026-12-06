from copy import deepcopy

from zmena.domain.semantic_engine.core.link import Link


class Context:
    def __init__(self, links: list[Link]) -> None:
        self.links: list[Link] = links

    def __repr__(self) -> str:
        return f"Context(links={len(self.links)})"

    def original_links(self) -> list[Link]:
        return self.links

    def cloned_links(self) -> list[Link]:
        return deepcopy(self.links)
