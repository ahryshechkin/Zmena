from zmena.domain.delta_crawler.kinds.status import StatusKind


class DiffEntry:
    def __init__(self, entry: str) -> None:
        self.status: StatusKind = StatusKind(entry.split("\t", maxsplit=1)[0])
        self.pathname: str = entry.split("\t")[1]

    def __repr__(self) -> str:
        return f"DiffEntry(status={self.status})"

    def path(self) -> str:
        return self.pathname.replace("\\", "/")

    def has_before(self) -> bool:
        return self.status in {StatusKind.DELETED, StatusKind.MODIFIED}

    def has_after(self) -> bool:
        return self.status in {StatusKind.ADDED, StatusKind.MODIFIED}
