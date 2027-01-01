from decimal import Decimal
from unittest.mock import Mock

import pytest

from meeting_minutes.config import Settings
from meeting_minutes.cost import estimate_cost
from meeting_minutes.service import (
    InputError,
    generate_minutes,
    validate_notes,
)


def test_validate_notes():
    assert validate_notes("  Team meeting  ") == "Team meeting"


def test_validate_empty_notes():
    with pytest.raises(InputError):
        validate_notes("   ")


def test_estimate_cost():
    result = estimate_cost(
        1000,
        500,
        Decimal("1.00"),
        Decimal("2.00"),
    )

    assert result == Decimal("0.002")


def test_generate_minutes():
    client = Mock()

    client.models.generate_content.return_value = Mock(
        text="# Meeting Minutes\nTeam discussed project progress.",
        usage_metadata=Mock(
            prompt_token_count=100,
            candidates_token_count=200,
            total_token_count=300,
        ),
    )

    settings = Settings(
        model="test-model",
        max_output_tokens=1200,
        input_cost_per_million=None,
        output_cost_per_million=None,
    )

    result = generate_minutes(
        "Team discussed project progress.",
        settings,
        client=client,
    )

    assert "Meeting Minutes" in result.minutes
    assert result.usage.input_tokens == 100
    assert result.usage.output_tokens == 200
    assert result.usage.total_tokens == 300
    client.models.generate_content.assert_called_once()
