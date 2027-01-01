"""Calculate estimated Gemini API costs."""

from decimal import Decimal

ONE_MILLION = Decimal(1000000)


def estimate_cost(
    input_tokens: int,
    output_tokens: int,
    input_rate_per_million: Decimal | None,
    output_rate_per_million: Decimal | None,
) -> Decimal | None:

    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("Token counts cannot be negative.")

    if input_rate_per_million is None or output_rate_per_million is None:
        return None

    return (
        Decimal(input_tokens) * input_rate_per_million
        + Decimal(output_tokens) * output_rate_per_million
    ) / ONE_MILLION