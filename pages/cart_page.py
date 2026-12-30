from playwright.sync_api import Page
from pages.base_page import BasePage
from locators.cart_locators import CartLocators


class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.elements = {
            "Title": page.locator(CartLocators.TITLE),
            "Checkout": page.locator(CartLocators.CHECKOUT_BUTTON),
        }
