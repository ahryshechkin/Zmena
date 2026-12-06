from zmena.domain.semantic_engine.core.link import Link


class Decision:
    def __init__(self, links: list[Link]) -> None:
        self.links: list[Link] = links

    def __repr__(self) -> str:
        return f"Decision(links={len(self.links)})"

    def candidates(self) -> list[Link]:
        return self.links

    def winners(self) -> list[Link]:
        occupied_fragments = set()
        links = []

        for candidate in sorted(self.candidates(), reverse=True):
            left, right = candidate.fragments()
            if left in occupied_fragments or right in occupied_fragments:
                continue

            occupied_fragments.add(left)
            occupied_fragments.add(right)
            links.append(candidate)

        return links
