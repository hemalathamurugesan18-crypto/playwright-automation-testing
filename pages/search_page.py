class SearchPage:
    URL = "https://automationexercise.com/products"

    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto(self.URL)

    def search_product(self, product_name):
        self.page.fill("input#search_product", product_name)
        self.page.click("button#submit_search")

    def get_search_results(self):
        return self.page.locator(".productinfo").all()

    def has_results(self):
        return len(self.get_search_results()) > 0
