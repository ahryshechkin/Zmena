from zmena.domain.delta_crawler.kinds.preset import PresetKind


class Preset:
    def __init__(self, kind) -> None:
        self.kind: PresetKind = kind

    def __repr__(self) -> str:
        return f"Preset(kind={self.kind})"
