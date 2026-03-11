import pytest
from pages.cart_page import CartPage


class TestCart:

    def test_add_product_to_cart(self, page):
        """Test that a product can be added to the cart"""
        cart_page = CartPage(page)
        cart_page.navigate()
        cart_page.add_first_product_to_cart()
        cart_page.close_modal()
        cart_page.go_to_cart()

        assert cart_page.is_cart_not_empty(), "Cart should have at least one product after adding"

    def test_cart_page_loads(self, page):
        """Test that the cart page loads correctly"""
        cart_page = CartPage(page)
        cart_page.go_to_cart()

        assert page.url.__contains__("view_cart"), "Should be on the cart page"
