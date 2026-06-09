from utils.logger import logger

class BasePage:

    def __init__(self, page):
        self.page = page

    def click(self, locator):
        logger.info(f"CLICK -> {locator}")
        self.page.locator(locator).click()

    def fill(self, locator, text):
        logger.info(f"FILL -> {locator} = {text}")
        self.page.locator(locator).fill(text)

    def get_text(self, locator):
        logger.info(f"GET TEXT -> {locator}")
        return self.page.locator(locator).text_content()