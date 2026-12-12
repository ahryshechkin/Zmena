from zmena.domain.delta_crawler.criteria.criterion import Criterion
from zmena.domain.delta_crawler.criteria.excluded_directories import ExcludedDirectoriesCriterion
from zmena.domain.delta_crawler.criteria.excluded_extensions import ExcludedExtensionsCriterion
from zmena.domain.delta_crawler.criteria.included_directories import IncludedDirectoriesCriterion
from zmena.domain.delta_crawler.criteria.included_extensions import IncludedExtensionsCriterion
from zmena.domain.delta_crawler.kinds.preset import PresetKind
from zmena.domain.delta_crawler.presets.preset import Preset


class CriterionPreset(Preset):
    def __init__(self) -> None:
        super().__init__(PresetKind.CRITERIA)
        self.excluded_directories: Criterion = ExcludedDirectoriesCriterion([])
        self.excluded_extensions: Criterion = ExcludedExtensionsCriterion([])
        self.included_directories: Criterion = IncludedDirectoriesCriterion([])
        self.included_extensions: Criterion = IncludedExtensionsCriterion([".sql"])

    def default(self) -> list[Criterion]:
        return [
            self.excluded_directories,
            self.excluded_extensions,
            self.included_directories,
            self.included_extensions,
        ]
