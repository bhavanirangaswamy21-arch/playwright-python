from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from utils.config import USERNAME, PASSWORD

def test_complete_checkout(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)
    checkout = CheckoutPage(page)

    login.load()
    login.login(USERNAME, PASSWORD)

    inventory.add_product_to_cart()
    inventory.open_cart()

    checkout.checkout(
        "John",
        "Doe",
        "90001"
    )

    assert "checkout-complete" in page.url


def test_checkout_without_information(page):

    login = LoginPage(page)

    login.load()
    login.login(USERNAME, PASSWORD)

    page.locator("#add-to-cart-sauce-labs-backpack").click()

    page.locator(".shopping_cart_link").click()

    page.locator("#checkout").click()

    page.locator("#continue").click()

    error_msg = page.locator("h3").text_content()

    assert "First Name is required" in error_msg

