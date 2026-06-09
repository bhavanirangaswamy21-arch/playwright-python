from pages.base_page import BasePage

class CheckoutPage(BasePage):

    CHECKOUT = "#checkout"
    FIRST_NAME = "#first-name"
    LAST_NAME = "#last-name"
    ZIP_CODE = "#postal-code"
    CONTINUE = "#continue"
    FINISH = "#finish"

    def checkout(self, first_name, last_name, zip_code):

        self.click(self.CHECKOUT)

        self.fill(self.FIRST_NAME, first_name)
        self.fill(self.LAST_NAME, last_name)
        self.fill(self.ZIP_CODE, zip_code)

        self.click(self.CONTINUE)
        self.click(self.FINISH)