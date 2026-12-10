import re

import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage
from pages.footer_component import FooterComponent
from pages.home_page import HomePage

pytestmark = pytest.mark.ui


def test_price_slider_lower_maximum_limits_visible_prices(page):
    """Goal: price slider. Precondition: loaded catalog. Expected: cap decreases and prices stay in range."""
    home = HomePage(page).open()
    expect(home.price_slider_max).to_be_visible()
    previous = int(home.price_slider_max.get_attribute("aria-valuenow"))
    home.lower_price_cap()
    maximum = int(home.price_slider_max.get_attribute("aria-valuenow"))
    assert maximum < previous, "Dragging the upper thumb must lower the actual price cap"
    expect(home.product_prices.first).to_be_visible()
    lower = int(home.price_slider_min.get_attribute("aria-valuenow"))
    prices = home.prices()
    assert all(lower <= price <= maximum for price in prices), f"Range {lower}..{maximum}, prices={prices}"


def test_contact_upload_empty_text_file_sends_message(logged_in_page, empty_attachment):
    """Goal: upload. Precondition: own account, 0-byte txt. Expected: confirmation after submission."""
    contact = ContactPage(logged_in_page).open()
    uploads = []
    logged_in_page.on("response", lambda response: uploads.append(response)
                      if "/attach-file" in response.url else None)
    contact.write_message("customer-service", "Our student group is checking the empty attachment upload flow.")
    contact.attach(str(empty_attachment)).submit()
    expect(contact.success).to_contain_text("Thanks for your message")
    assert any(response.ok for response in uploads), "No successful attachment upload request was sent"


def test_footer_github_link_opens_separate_tab(page):
    """Goal: new tab. Precondition: catalog loaded. Expected: GitHub tab opens and original page stays usable."""
    home = HomePage(page).open()
    footer = FooterComponent(page)
    expect(footer.github_link).to_be_visible()
    popup = footer.open_github()
    try:
        expect(popup).to_have_url(re.compile(r"https://github\.com/[^/]+/practice-software-testing/?$"))
        expect(home.search_box).to_be_editable()
    finally:
        popup.close()

