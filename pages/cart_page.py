class CartPage:
    URL = "https://automationexercise.com/products"
    CART_URL = "https://automationexercise.com/view_cart"

    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto(self.URL)

    def add_first_product_to_cart(self):
        # Hover over first product to reveal Add to Cart button
        first_product = self.page.locator(".product-image-wrapper").first
        first_product.hover()
        self.page.locator(".add-to-cart").first.click()

    def close_modal(self):
        # Close the "Added to Cart" popup if visible
        if self.page.is_visible("button.close-modal"):
            self.page.click("button.close-modal")

    def go_to_cart(self):
        self.page.goto(self.CART_URL)

    def is_cart_not_empty(self):
        return self.page.locator("#cart_info_table tbody tr").count() > 0
