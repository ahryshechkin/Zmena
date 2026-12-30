from zmena.application.handoffs.sql_intake.messages.outbound import SQLIntakeOutboundMessage
from zmena.application.kinds.pipeline import PipelineKind
from zmena.application.pipelines.pipeline import Pipeline
from zmena.domain.sql_intake.core.document import Document
from zmena.domain.sql_intake.core.sql_table_definition import SQLTableDefinition


class SQLIntakePipeline(Pipeline):
    def __init__(self, message):
        super().__init__(PipelineKind.SQL_INTAKE)
        self.message = message

    def run(self):
        doc_before = Document(self.message.before)
        snippet_before = doc_before.tables()[0]
        tab_before = SQLTableDefinition(snippet_before.slice())

        doc_after = Document(self.message.after)
        snippet_after = doc_after.tables()[0]
        tab_after = SQLTableDefinition(snippet_after.slice())

        return SQLIntakeOutboundMessage(
            dialect=self.message.dialect,
            release_batch=self.message.release_batch,
            tab_name=tab_before.name(),
            before=tab_before.columns(),
            after=tab_after.columns(),
        )
