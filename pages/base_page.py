from playwright.sync_api import Page, expect


class BasePage:
    URL = "https://www.saucedemo.com"

    def open(self):
        self.page.goto(self.URL)

    def __init__(self, page: Page):
        self.page = page
        self.elements = {}

    def click(self, name: str):
        self.elements[name].click()

    def enter_text(self, name: str, text: str):
        field = self.elements[name]
        field.fill(text)
        expect(field).to_have_value(text)

    def check_visible(self, name: str):
        expect(self.elements[name]).to_be_visible()

    def check_text(self, name: str, text: str):
        expect(self.elements[name]).to_contain_text(text)

    def check_not_visible(self, name: str):
        expect(self.elements[name]).to_be_hidden()