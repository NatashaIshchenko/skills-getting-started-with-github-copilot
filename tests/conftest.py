from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture(autouse=True)
def reset_activities():
    # Arrange a clean copy of the activity data for each test.
    initial_activities = deepcopy(activities)

    yield

    activities.clear()
    activities.update(deepcopy(initial_activities))


@pytest.fixture
def client():
    return TestClient(app)
