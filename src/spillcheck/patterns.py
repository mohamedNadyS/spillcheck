from dataclasses import dataclass
import re
@dataclass
class Pattern:
    type:str
    pattern:re.Pattern
    replacement:str

PATTERNS=[
    Pattern(type="password",
        pattern=re.compile(r"""(\b(?:pwd|password|passwd)['"]?\s*[=:]\s*)(?:(["'])((?:\\.|[^\\])*?)\2|([^\s"',;\]\)\}]+))""",re.I),
        replacement=r"\1[PASSWORD]"),

    Pattern(type="api_key",
        pattern=re.compile(r"""(\b(?:API[-_]?KEY|token|access[-_]?token|secret[-_]?key|bearer)["']?\s*[=:]?\s*)["']?[a-zA-Z0-9.\-_]{16,}["']?""",re.I),
        replacement=r"\1[API_KEY]"),

    Pattern(type="db_url",
            pattern=re.compile(r"\b([a-zA-Z]+://[^:\s]+:)([^@\s]+)(@)",re.I),
            replacement=r"\1[DB]\3"),
]
