from playwright.sync_api import Page
from pages.base_page import BasePage
from locators.checkout_locators import CheckoutLocators


class CheckoutPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.elements = {
            "First name": page.locator(CheckoutLocators.FIRST_NAME),
            "Last name": page.locator(CheckoutLocators.LAST_NAME),
            "Postal code": page.locator(CheckoutLocators.POSTAL_CODE),
            "Continue": page.locator(CheckoutLocators.CONTINUE_BUTTON),
            "Error message": page.locator(CheckoutLocators.ERROR_MESSAGE),
            "First product": page.locator(CheckoutLocators.PRODUCT_NAME).nth(0),
            "Second product": page.locator(CheckoutLocators.PRODUCT_NAME).nth(1),
            "Item total": page.locator(CheckoutLocators.ITEM_TOTAL),
            "Product prices": page.locator(CheckoutLocators.PRODUCT_PRICE),
            "Finish": page.locator(CheckoutLocators.FINISH_BUTTON),
            "Confirmation": page.locator(CheckoutLocators.CONFIRMATION),
            "Generate PDF": page.locator(CheckoutLocators.PDF_BUTTON),
        }
