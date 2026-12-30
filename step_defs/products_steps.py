from pytest_bdd import step, parsers


@step(parsers.parse('the product "{product}" is added to the cart'))
def add_product(app_pages, product):
    app_pages["Products"].add_to_cart(product)
