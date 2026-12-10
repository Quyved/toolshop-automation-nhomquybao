import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_status_available_returns_toolshop_metadata(api):
    """Goal: API health. Precondition: configured API. Expected: 200 and metadata object."""
    response = api.get("/status")
    expect(response).to_be_ok()
    assert response.status == 200
    body = response.json()
    assert isinstance(body, dict) and isinstance(body["version"], str)


def test_login_owned_account_returns_bearer_token(api, test_user):
    """Goal: POST login. Precondition: own account. Expected: 200 and nonempty access token."""
    response = api.post("/users/login", data={
        "email": test_user["email"], "password": test_user["password"]
    })
    expect(response).to_be_ok()
    body = response.json()
    assert isinstance(body["access_token"], str) and body["access_token"]
    assert body["token_type"].lower() == "bearer"

