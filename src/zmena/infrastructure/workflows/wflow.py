import re

import sqlglot
from sqlglot import exp
from sqlglot.errors import ParseError

from zmena.application.handoffs.delta_crawler.from_commit_catalog import (
    CommitCatalogToDeltaCrawlerHandoff,
)
from zmena.application.pipelines.delta_crawler import DeltaCrawlerPipeline
from zmena.domain.migration_forge.core.release_batch import ReleaseBatch
from zmena.domain.migration_forge.dialects.postgresql import PostgreSQLDialect
from zmena.domain.sql_intake.core.document import Document
from zmena.infrastructure.adapters.catalogs.commit import CommitCatalog

DDL_START = re.compile(r"(?im)^[ \t]*(?:CREATE|ALTER)\b")


def parse_with_recovery(text: str) -> list[exp.Expr]:
    starts = [0]
    starts.extend(match.start() for match in DDL_START.finditer(text) if match.start() != 0)

    first_error: ParseError | None = None

    for start in starts:
        try:
            statements = sqlglot.parse(text[start:])
        except ParseError as error:
            if first_error is None:
                first_error = error
            continue

        return [
            statement for statement in statements if isinstance(statement, (exp.Create, exp.Alter))
        ]

    if first_error is not None:
        raise first_error

    return []


dialect = PostgreSQLDialect()
release_batch = ReleaseBatch()
catalog = CommitCatalog()
# catalog.cleanup_demo_repo()
# catalog.build_demo_repo()

handoff = CommitCatalogToDeltaCrawlerHandoff("v0.1.014", "v0.1.015", dialect, release_batch)
dci_message = handoff.prepare()

pipeline = DeltaCrawlerPipeline(dci_message)
for dco_message in pipeline.run():
    r = parse_with_recovery(dco_message.after)
    document = Document(dco_message.after)
    print(r, document.summary())
