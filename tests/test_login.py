from playwright.sync_api import Page, expect


def test_successful_login(page: Page):
    # Open the shop
    page.goto("https://www.saucedemo.com")

    # Log in
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()

    # Check that the products page opened
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".title")).to_have_text("Products")