from playwright.sync_api import Page
from pages.base_page import BasePage
from locators.products_locators import ProductsLocators


class ProductsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.elements = {
            "Title": page.locator(ProductsLocators.TITLE),
        }