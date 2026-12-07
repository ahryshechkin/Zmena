from zmena.domain.semantic_engine.kinds.lens import LensKind


class Lens:
    def __init__(self, kind: LensKind) -> None:
        self.kind: LensKind = kind

    def __repr__(self) -> str:
        return f"Lens(kind={self.kind})"
