"""Environment adapters and isolated contexts, shared by PROD and BUGGY."""
import json
import os
import re
import secrets
import string
import uuid
from pathlib import Path
from urllib.parse import urlsplit

import pytest
from playwright.sync_api import APIRequestContext, Playwright, expect

from pages.base_page import BasePage
from pages.login_page import LoginPage


def _load_dotenv():
    path = Path(__file__).with_name(".env")
    if path.exists():
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            if line.strip() and not line.lstrip().startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


_load_dotenv()


def _require_env(name):
    value = os.getenv(name, "").rstrip("/")
    if not value:
        raise pytest.UsageError(f"Missing {name}. Copy .env.example to .env first.")
    return value


@pytest.fixture(scope="session")
def base_url():
    return _require_env("BASE_URL")


@pytest.fixture(scope="session")
def api_url():
    return _require_env("API_URL")


@pytest.fixture(scope="session")
def github_url_pattern():
    # Đọc mẫu URL mong đợi từ cấu hình để kiểm tra tab GitHub, không viết cứng trong test.
    value = _require_env("GITHUB_URL_PATTERN")
    try:
        return re.compile(value)
    except re.error as error:
        raise pytest.UsageError("GITHUB_URL_PATTERN must be a valid regular expression") from error


@pytest.fixture(scope="session", autouse=True)
def configure_playwright(playwright: Playwright):
    playwright.selectors.set_test_id_attribute("data-test")
    expect.set_options(timeout=15_000)
    BasePage.route_prefix = os.getenv("ROUTE_PREFIX", "")
    BasePage.user_menu_test_id = os.getenv("USER_MENU_TEST_ID", "nav-menu")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "locale": "en-US",
            "viewport": {"width": 1440, "height": 1000}}


@pytest.fixture(scope="session")
def session_api(playwright, api_url):
    """Only account setup uses this session client; tests use the traced api fixture."""
    context = playwright.request.new_context(
        base_url=api_url, extra_http_headers={"Accept": "application/json"}
    )
    yield context
    context.dispose()


@pytest.fixture
def api(playwright, api_url) -> APIRequestContext:
    """pytest-playwright 0.10 records standalone API traces when --tracing is enabled."""
    context = playwright.request.new_context(
        base_url=api_url, extra_http_headers={"Accept": "application/json"}
    )
    yield context
    context.dispose()


def strong_password():
    alphabet = string.ascii_letters + string.digits
    return "Qa!" + "".join(secrets.choice(alphabet) for _ in range(20)) + "1a"


def new_email():
    return f"nhom-quybao-{uuid.uuid4().hex}@example.com"


def register_user(api, email, password):
    address = {"street": "1 Test St", "city": "Hanoi", "state": "HN",
               "country": "VN", "postal_code": "100000"}
    payload = {"first_name": "QA", "last_name": "Bot", "address": address,
               "phone": "0123456789", "dob": "1995-01-01", "email": email,
               "password": password}
    schema = os.getenv("REGISTER_SCHEMA", "modern")
    if schema == "legacy":
        payload.update(address=address["street"], city=address["city"],
                       state=address["state"], country=address["country"],
                       postcode=address["postal_code"])
    elif schema != "modern":
        raise pytest.UsageError("REGISTER_SCHEMA must be modern or legacy")
    return api.post("/users/register", data=payload)


@pytest.fixture(scope="session")
def test_user(session_api):
    """One owned account per session/xdist worker; never use shared sample users."""
    email, password = new_email(), strong_password()
    response = register_user(session_api, email, password)
    assert response.status == 201, f"Registration failed: HTTP {response.status}"
    return {"email": email, "password": password, "id": response.json()["id"]}


@pytest.fixture(scope="session")
def auth_token(session_api, test_user):
    response = session_api.post("/users/login", data={
        "email": test_user["email"], "password": test_user["password"]
    })
    expect(response).to_be_ok()
    return response.json()["access_token"]


@pytest.fixture(scope="session")
def auth_headers(auth_token):
    return {"Authorization": f"Bearer {auth_token}"}


@pytest.fixture(scope="session")
def auth_state(browser, base_url, test_user, tmp_path_factory):
    """Login once in UI; storage_state does not include sessionStorage."""
    directory = tmp_path_factory.mktemp("auth")
    storage_path = directory / "storage.json"
    session_path = directory / "session.json"
    context = browser.new_context(base_url=base_url, locale="en-US")
    try:
        page = context.new_page()
        LoginPage(page).open().login(test_user["email"], test_user["password"])
        expect(page).to_have_url(re.compile(r"/account$"))
        context.storage_state(path=str(storage_path))
        key = os.getenv("TOKEN_KEY", "auth-token")
        value = page.evaluate("key => sessionStorage.getItem(key)", key)
        session_path.write_text(json.dumps({key: value} if value else {}), encoding="utf-8")
    finally:
        context.close()
    parts = urlsplit(base_url)
    return {"storage": str(storage_path), "session": str(session_path),
            "origin": f"{parts.scheme}://{parts.netloc}"}


@pytest.fixture
def logged_in_page(new_context, auth_state):
    """Restore only auth into a fresh context; no cart state is reused."""
    context = new_context(storage_state=auth_state["storage"])
    values = json.loads(Path(auth_state["session"]).read_text(encoding="utf-8"))
    context.add_init_script("""(() => {
      const auth = %s;
      if (location.origin === auth.origin) {
        for (const [key, value] of Object.entries(auth.values)) sessionStorage.setItem(key, value);
      }
    })();""" % json.dumps({"origin": auth_state["origin"], "values": values}))
    return context.new_page()


@pytest.fixture
def owned_page(logged_in_page):
    """All cart writes use an owned account in an isolated browser context."""
    return logged_in_page


@pytest.fixture
def empty_attachment(tmp_path):
    file = tmp_path / "empty.txt"
    file.write_bytes(b"")
    return file


def pytest_collection_modifyitems(items):
    for item in items:
        item.add_marker(pytest.mark.regression)
