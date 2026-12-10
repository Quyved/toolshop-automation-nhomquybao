import re

from playwright.sync_api import Page


class FooterComponent:
    """One locator also supports the older Docker footer without a data-test id."""

    def __init__(self, page: Page):
        self.page = page
        self.github_link = page.locator("footer").get_by_role(
            "link", name=re.compile("GitHub", re.IGNORECASE)
        ).first

    def open_github(self):
        with self.page.expect_popup() as popup:
            self.github_link.click()
        return popup.value
