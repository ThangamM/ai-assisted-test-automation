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

    def select_option(self, name: str, option: str):
        self.elements[name].select_option(label=option)

    def get_prices(self, name: str):
        texts = self.elements[name].all_inner_texts()
        prices = [float(text.replace("$", "")) for text in texts]
        assert prices, "No prices found"
        return prices

    def check_low_to_high(self, name: str):
        prices = self.get_prices(name)
        assert prices == sorted(prices), f"Not sorted: {prices}"

    def check_high_to_low(self, name: str):
        prices = self.get_prices(name)
        assert prices == sorted(prices, reverse=True), f"Not sorted: {prices}"

    def get_amount(self, name: str):
        text = self.elements[name].inner_text()
        return float(text.split("$")[1])

    def check_sum(self, name: str, prices_name: str):
        amount = self.get_amount(name)
        expected = round(sum(self.get_prices(prices_name)), 2)
        assert amount == expected, f"{name} is {amount}, but the prices add up to {expected}"

    def check_pdf_download(self, name: str):
        with self.page.expect_download() as download_info:
            self.elements[name].click()
        download = download_info.value
        assert download.suggested_filename.endswith(".pdf")
        download.save_as("test-results/order.pdf")
        with open("test-results/order.pdf", "rb") as file:
            assert file.read(4) == b"%PDF", "The file is not a real PDF"
