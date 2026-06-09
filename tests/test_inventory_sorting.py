from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import USERNAME, PASSWORD


def test_sort_name_a_to_z(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(USERNAME, PASSWORD)

    inventory.select_sort_option("az")

    product_names = inventory.get_product_names()

    assert product_names == sorted(product_names)


def test_sort_name_z_to_a(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(USERNAME, PASSWORD)

    inventory.select_sort_option("za")

    product_names = inventory.get_product_names()

    assert product_names == sorted(
        product_names,
        reverse=True
    )


def test_sort_price_low_to_high(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(USERNAME, PASSWORD)

    inventory.select_sort_option("lohi")

    prices = inventory.get_product_prices()

    assert prices == sorted(prices)


def test_sort_price_high_to_low(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(USERNAME, PASSWORD)

    inventory.select_sort_option("hilo")

    prices = inventory.get_product_prices()

    assert prices == sorted(
        prices,
        reverse=True
    )