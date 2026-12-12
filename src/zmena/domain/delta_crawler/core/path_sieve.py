from zmena.domain.delta_crawler.core.diff_entry import DiffEntry
from zmena.domain.delta_crawler.presets.criteria import CriterionPreset
from zmena.domain.delta_crawler.presets.preset import Preset


class PathSieve:
    def __init__(self, entries: list[DiffEntry]) -> None:
        self.entries: list[DiffEntry] = entries
        self.preset: Preset = CriterionPreset()

    def __repr__(self) -> str:
        return f"PathSieve(entries={len(self.entries)})"

    def filter(self) -> list[DiffEntry]:
        selected_entries = self.entries
        for criterion in self.preset.default():
            selected_entries = criterion.apply(selected_entries)

        return selected_entries
