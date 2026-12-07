from zmena.domain.semantic_engine.kinds.preset import PresetKind


class Preset:
    def __init__(self, kind: PresetKind) -> None:
        self.kind: PresetKind = kind

    def __repr__(self) -> str:
        return f"Preset(kind={self.kind})"
