"""Shared fixtures for DashSnap integration tests."""

from __future__ import annotations

import pytest
from pytest_homeassistant.common import MockConfigEntry

from custom_components.dashsnap.const import CONF_BASE_URL, DOMAIN


@pytest.fixture
def mock_config_entry():
    return MockConfigEntry(
        version=1,
        domain=DOMAIN,
        title="DashSnap",
        data={
            CONF_BASE_URL: "http://dashsnap:8099",
        },
        entry_id="test_entry_id",
        unique_id=DOMAIN,
    )
