from decimal import Decimal

import pytest

from meeting_minutes.cost import estimate_cost


def test_estimate_cost():
    cost = estimate_cost(
    input_tokens=1_000_000,
    output_tokens=2_000_000,
    input_rate_per_million=Decimal("0.15"),
    output_rate_per_million=Decimal("0.60"),
    ) 
    assert cost == Decimal("1.35")

def test_cost_is_unknown_without_rates():
    cost = estimate_cost(
    input_tokens=100,
    output_tokens=50,
    input_rate_per_million=None,
    output_rate_per_million=None,
    )
    assert cost is None


def test_negative_tokens_are_rejected():
    with pytest.raises(ValueError, match="cannot be negative"):
        estimate_cost(
        input_tokens=-1,
        output_tokens=10,
        input_rate_per_million=Decimal(1),
        output_rate_per_million=Decimal(1),
    )
