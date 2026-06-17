import re
from dataclasses import dataclass, field


@dataclass
class ValidationResult:
    passed: bool
    errors: list = field(default_factory=list)


def validate_caption(caption: str, required_cta: str | None) -> ValidationResult:
    errors = []

    if re.search(r"#\w+", caption):
        errors.append("hashtags in caption body: move them to the first comment")

    if required_cta and required_cta not in caption:
        errors.append(f"missing required CTA: expected '{required_cta}' in caption")

    return ValidationResult(passed=len(errors) == 0, errors=errors)


def validate_hashtags(hashtags: list[str]) -> ValidationResult:
    errors = []

    if not (10 <= len(hashtags) <= 12):
        errors.append(f"expected 10-12 hashtags, got {len(hashtags)}")

    return ValidationResult(passed=len(errors) == 0, errors=errors)
