import re
from utilities.part_one_document_censor import PartOneDocumentCensor


class PartTwoDocumentCensor(PartOneDocumentCensor):
    
    def __init__(self, document_content: str, censored_words: str):
        super().__init__(document_content, censored_words)

    def _build_combined_regex(self):
        return super()._build_combined_regex()
    
    def _replace_match(self, match):
        self.redaction_map[self.censored_counter] = match.group()
        self.censored_counter += 1
        return "XXXX"
    
    def redact_document(self):
        self.redaction_map = {}
        self.censored_counter = 0

        self.document_content = self.compiled_regex.sub(
            self._replace_match,
            self.document_content
        )

        return (
            self.document_content,
            self.redaction_map
        )