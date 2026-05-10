import re


class DocumentRestorer:
    
    @staticmethod
    def unredact_document(redacted_content: str, redaction_map: dict) -> str:
        censored_counter = 0   
        parts = re.split(r'(XXXX)', redacted_content)
        restored_parts = []

        for part in parts:
            if part == "XXXX":
                restored_parts.append(redaction_map[str(censored_counter)] )
                censored_counter += 1

            else:
                restored_parts.append(part)

        return "".join(restored_parts)