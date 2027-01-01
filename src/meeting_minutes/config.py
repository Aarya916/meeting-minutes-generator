import os
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation


class ConfigurationError(RuntimeError):
    pass


@dataclass(frozen=True)
class Settings:
    model: str
    max_output_tokens: int
    input_cost_per_million: Decimal | None
    output_cost_per_million: Decimal | None


def _positive_int(name: str, default: int) -> int:
    raw_value = os.getenv(name)

    if not raw_value or not raw_value.strip():
        return default

    try:
        value = int(raw_value)
    except ValueError as exc:
        raise ConfigurationError(f"{name} must be an integer.") from exc

    if value <= 0:
        raise ConfigurationError(f"{name} must be greater than zero.")

    return value


def _optional_rate(name: str) -> Decimal | None:
    raw_value = os.getenv(name)

    if not raw_value or not raw_value.strip():
        return None

    try:
        value = Decimal(raw_value.strip())
    except InvalidOperation as exc:
        raise ConfigurationError(f"{name} must be a valid number.") from exc

    if not value.is_finite() or value < 0:
        raise ConfigurationError(f"{name} must be non-negative.")

    return value


def load_settings() -> Settings:
    if not os.getenv("GEMINI_API_KEY", "").strip():
        raise ConfigurationError("GEMINI_API_KEY is missing from .env")

    return Settings(
        model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip(),
        max_output_tokens=_positive_int(
            "GEMINI_MAX_OUTPUT_TOKENS", 1200
        ),
        input_cost_per_million=_optional_rate(
            "GEMINI_INPUT_COST_PER_1M_TOKENS"
        ),
        output_cost_per_million=_optional_rate(
            "GEMINI_OUTPUT_COST_PER_1M_TOKENS"
        ),
    )