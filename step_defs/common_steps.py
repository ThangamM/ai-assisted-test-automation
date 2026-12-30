import pytest
from playwright.sync_api import expect
from pytest_bdd import step, parsers
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.pdf_reader import read_pdf

# Wait up to 10 seconds for each check, because some users have a slow shop
expect.set_options(timeout=10_000)


@pytest.fixture(autouse=True)
def launch_and_teardown(page):
    page.goto("https://www.saucedemo.com")
    yield
    
@pytest.fixture
def app_pages(page):
    return {"Login": LoginPage(page),
            "Products": ProductsPage(page),
            "Cart": CartPage(page),
            "Checkout": CheckoutPage(page),
            }


@step(parsers.parse('the "{page_name}" page is open'))
def open_page(app_pages, page_name):
    app_pages[page_name].open()


@step(parsers.re(r'"(?P<text>[^"]*)" is entered in the "(?P<name>[^"]*)" field on the "(?P<page_name>[^"]*)" page'))
def enter_text(app_pages, text, name, page_name):
    app_pages[page_name].enter_text(name, text)


@step(parsers.parse('the "{name}" button from the "{page_name}" page is clicked'))
def click_button(app_pages, name, page_name):
    app_pages[page_name].click(name)


@step(parsers.parse('the "{name}" on the "{page_name}" page contains "{text}"'))
def check_text(app_pages, name, page_name, text):
    app_pages[page_name].check_text(name, text)

@step(parsers.parse('the "{name}" on the "{page_name}" page is not displayed')) 
def check_not_displayed(app_pages,name, page_name):   
    app_pages[page_name].check_not_visible(name)


@step(parsers.parse('"{option}" is selected in the "{name}" on the "{page_name}" page'))
def select_option(app_pages, option, name, page_name):
    app_pages[page_name].select_option(name, option)


@step(parsers.parse('the "{name}" on the "{page_name}" page are sorted from low to high'))
def check_low_to_high(app_pages, name, page_name):
    app_pages[page_name].check_low_to_high(name)


@step(parsers.parse('the "{name}" on the "{page_name}" page are sorted from high to low'))
def check_high_to_low(app_pages, name, page_name):
    app_pages[page_name].check_high_to_low(name)


@step(parsers.parse('the "{name}" button on the "{page_name}" page downloads a PDF'))
def check_pdf_download(app_pages, name, page_name):
    app_pages[page_name].check_pdf_download(name)


@step(parsers.parse('the "{name}" on the "{page_name}" page is the sum of the "{prices_name}"'))
def check_sum(app_pages, name, page_name, prices_name):
    app_pages[page_name].check_sum(name, prices_name)


@step(parsers.parse('the PDF contains "{text}"'))
def check_pdf_text(text):
    pdf_text = read_pdf("test-results/order.pdf")
    assert text in pdf_text, f"'{text}' is not in the PDF:\n{pdf_text}"
