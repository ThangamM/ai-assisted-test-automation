from playwright.sync_api import Page
from pages.base_page import BasePage
from locators.products_locators import ProductsLocators


class ProductsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.elements = {
            "Title": page.locator(ProductsLocators.TITLE),
            "Add backpack": page.locator(ProductsLocators.ADD_BACKPACK),
            "Cart number": page.locator(ProductsLocators.CART_NUMBER),
            "Remove backpack": page.locator(ProductsLocators.REMOVE_BACKPACK),
            "Sort menu": page.locator(ProductsLocators.SORT_MENU),
            "Prices": page.locator(ProductsLocators.PRODUCT_PRICE),
            "Cart icon": page.locator(ProductsLocators.CART_ICON),
        }

    def add_to_cart(self, product: str):
        item = self.page.locator(ProductsLocators.PRODUCT).filter(has_text=product)
        item.get_by_role("button", name="Add to cart").click()
