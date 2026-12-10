import re

from pages.base_page import BasePage

# PROD loads the grid with "QUERY /products", BUGGY with "GET /products?...". Not /products/search.
PRODUCT_LIST = re.compile(r"/products(\?.*)?$")


class HomePage(BasePage):
    path = "/"

    def __init__(self, page):
        super().__init__(page)
        self.search_box = page.get_by_test_id("search-query")
        self.search_result_count = page.get_by_test_id("search-result-count")
        self.search_button = page.get_by_test_id("search-submit")
        self.search_caption = page.get_by_test_id("search-caption")
        self.search_completed = page.get_by_test_id("search_completed")
        self.product_names = page.get_by_test_id("product-name")
        self.no_results = page.get_by_test_id("no-results")
        self.sort_select = page.get_by_test_id("sort")
        self.sorting_completed = page.get_by_test_id("sorting_completed")
        self.filter_completed = page.get_by_test_id("filter_completed")
        self.product_prices = page.get_by_test_id("product-price")
        self.price_slider_min = page.get_by_role("slider").nth(0)
        self.price_slider_max = page.get_by_role("slider").nth(1)
        self.price_slider_bar = page.locator("ngx-slider .ngx-slider-full-bar")
        self.hammer_category = page.get_by_role("checkbox", name="Hammer", exact=True)

    def open(self):
        """Return only after the first product list has arrived.

        Race in Toolshop: if you search before the initial list arrives, the late initial list
        overwrites the search results. Waiting for that response is synchronisation, not an assertion.
        """
        with self.page.expect_response(lambda r: PRODUCT_LIST.search(r.url) is not None):
            super().open()
        return self

    def search(self, keyword: str):
        self.search_box.fill(keyword)
        self.search_button.click()
        return self

    def sort_by(self, value: str):
        """value: name,asc | name,desc | price,asc | price,desc"""
        self.sort_select.select_option(value)
        return self

    def filter_by_category(self, category_name: str):
        self.page.get_by_role("checkbox", name=category_name, exact=True).check()
        return self

    def lower_price_cap(self):
        """Drag the upper thumb left by a quarter of the whole price track."""
        self.price_slider_max.scroll_into_view_if_needed()
        thumb = self.price_slider_max.bounding_box()
        track = self.price_slider_bar.bounding_box()
        if thumb is None or track is None:
            raise RuntimeError("The price slider is not laid out")
        x, y = thumb["x"] + thumb["width"] / 2, thumb["y"] + thumb["height"] / 2
        self.page.mouse.move(x, y)
        self.page.mouse.down()
        with self.page.expect_response(lambda r: PRODUCT_LIST.search(r.url) is not None):
            self.page.mouse.move(x - track["width"] / 4, y, steps=10)
            self.page.mouse.up()
        return self

    def find_product(self, keyword: str, name: str):
        """Wait for search rendering before following a product link."""
        with self.page.expect_response(lambda r: "/products/search" in r.url):
            self.search(keyword)
        self.search_completed.wait_for(state="visible")
        return self.open_product(name)

    def product_card(self, name: str):
        # Exact name match: "Pliers" must not match "Combination Pliers".
        return self.product_names.filter(has_text=re.compile(rf"^\s*{re.escape(name)}\s*$"))

    def open_product(self, name: str):
        from pages.product_page import ProductPage

        self.product_card(name).first.click()
        return ProductPage(self.page)

    def prices(self) -> list[float]:
        return [float(p.replace("$", "")) for p in self.product_prices.all_inner_texts()]
