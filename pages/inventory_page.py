from pages.base_page import BasePage


class InventoryPage(BasePage):

    ADD_TO_CART = "#add-to-cart-sauce-labs-backpack"
    SHOPPING_CART = ".shopping_cart_link"

    SORT_DROPDOWN = ".product_sort_container"
    PRODUCT_NAMES = ".inventory_item_name"
    PRODUCT_PRICES = ".inventory_item_price"

    MENU_BUTTON = "#react-burger-menu-btn"
    ALL_ITEMS = "#inventory_sidebar_link"
    ABOUT = "#about_sidebar_link"
    LOGOUT = "#logout_sidebar_link"
    RESET_APP_STATE = "#reset_sidebar_link"

    def add_product_to_cart(self):
        self.click(self.ADD_TO_CART)

    def open_cart(self):
        self.click(self.SHOPPING_CART)

    def select_sort_option(self, value):
        self.page.select_option(self.SORT_DROPDOWN, value)

    def get_product_names(self):
        return self.page.locator(
            self.PRODUCT_NAMES
        ).all_text_contents()

    def get_product_prices(self):
        prices = self.page.locator(
            self.PRODUCT_PRICES
        ).all_text_contents()

        return [
            float(price.replace("$", ""))
            for price in prices
        ]

    def open_menu(self):
        self.click(self.MENU_BUTTON)

    def click_all_items(self):
        self.click(self.ALL_ITEMS)

    def click_about(self):
        self.click(self.ABOUT)

    def click_logout(self):
        self.click(self.LOGOUT)

    def click_reset_app_state(self):
        self.click(self.RESET_APP_STATE)


