import re

class PartOneDocumentCensor:
    
    def __init__(self, document_content: str, censored_words: str):
        self.censored_words = self._parse_censored_words(censored_words)
        self.document_content = document_content
        self.compiled_regex = self._build_combined_regex()

    def redact_document(self):
        self.document_content = self.compiled_regex.sub(
            "XXXX",
            self.document_content
        )
        return self.document_content

    def _parse_censored_words(self, input_string):
        phrases = re.findall(r'"([^"]+)"|\'([^\']+)\'', input_string)
        cleaned_phrases = []

        for match1, match2 in phrases:
            cleaned_phrases.append((match1 or match2).lower())

        temp = re.sub(r'"[^"]+"|\'[^\']+\'', '', input_string)

        single_words = [
            word.strip().lower()
            for word in re.split(r'[,\s]+', temp)
            if word.strip()
        ]

        unsorted_set = set(cleaned_phrases + single_words)
        return sorted(unsorted_set, key=len, reverse=True)
    
    def _build_combined_regex(self):
        patterns = []
        for pattern in self.censored_words:
            escaped = re.escape(pattern)
            escaped = escaped.replace(r'\ ',r'\s+')
            patterns.append(escaped)
            
        combined = "|".join(patterns)
        return re.compile(
            rf'\b(?:{combined})\b',
            flags=re.IGNORECASE
        )