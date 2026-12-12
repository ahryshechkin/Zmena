from pathlib import Path

from zmena.domain.delta_crawler.core.diff_entry import DiffEntry
from zmena.domain.delta_crawler.criteria.criterion import Criterion
from zmena.domain.delta_crawler.kinds.criterion import CriterionKind


class ExcludedDirectoriesCriterion(Criterion):
    def __init__(self, excluded_directories: list[str]) -> None:
        super().__init__(CriterionKind.EXCLUDED_DIRECTORIES)
        self.excluded_directories: list[str] = excluded_directories

    def apply(self, entries: list[DiffEntry]) -> list[DiffEntry]:
        return [
            entry
            for entry in entries
            if not any(
                directory.replace("\\", "/").strip("/") in Path(entry.path()).parent.as_posix()
                for directory in self.excluded_directories
            )
        ]
