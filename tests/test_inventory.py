from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import USERNAME, PASSWORD


def test_add_product_to_cart(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(USERNAME, PASSWORD)

    inventory.add_product_to_cart()

    cart_badge = page.locator(".shopping_cart_badge").text_content()

    assert cart_badge == "1"


def test_remove_product_from_cart(page):

    login = LoginPage(page)

    login.load()
    login.login(USERNAME, PASSWORD)

    page.locator("#add-to-cart-sauce-labs-backpack").click()
    page.locator("#remove-sauce-labs-backpack").click()

    assert page.locator(".shopping_cart_badge").count() == 0


def test_sort_products_az(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(USERNAME, PASSWORD)

    inventory.select_sort_option("az")

    product_names = inventory.get_product_names()

    assert product_names == sorted(product_names)


def test_sort_products_za(page):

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


def test_hamburger_menu_items_visible(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(USERNAME, PASSWORD)

    inventory.open_menu()

    assert page.locator(
        inventory.ALL_ITEMS
    ).is_visible()

    assert page.locator(
        inventory.ABOUT
    ).is_visible()

    assert page.locator(
        inventory.LOGOUT
    ).is_visible()

    assert page.locator(
        inventory.RESET_APP_STATE
    ).is_visible()


def test_logout(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(USERNAME, PASSWORD)

    inventory.open_menu()
    inventory.click_logout()

    assert page.url == "https://www.saucedemo.com/"


def test_reset_app_state(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(USERNAME, PASSWORD)

    inventory.add_product_to_cart()

    badge_count = page.locator(
        ".shopping_cart_badge"
    ).text_content()

    assert badge_count == "1"

    inventory.open_menu()
    inventory.click_reset_app_state()

    assert page.locator(
        ".shopping_cart_badge"
    ).count() == 0