from pathlib import Path

from zmena.domain.delta_crawler.core.diff_entry import DiffEntry
from zmena.domain.delta_crawler.criteria.criterion import Criterion
from zmena.domain.delta_crawler.kinds.criterion import CriterionKind


class ExcludedExtensionsCriterion(Criterion):
    def __init__(self, excluded_extensions: list[str]) -> None:
        super().__init__(CriterionKind.EXCLUDED_EXTENSIONS)
        self.excluded_extensions: list[str] = excluded_extensions

    def apply(self, entries: list[DiffEntry]) -> list[DiffEntry]:
        return [
            entry
            for entry in entries
            if not any(
                Path(entry.path()).suffix.endswith(f".{extension.lstrip('.')}")
                for extension in self.excluded_extensions
            )
        ]
