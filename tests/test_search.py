import pytest
from pages.search_page import SearchPage


class TestSearch:

    def test_search_existing_product(self, page):
        """Test that searching for a valid product returns results"""
        search_page = SearchPage(page)
        search_page.navigate()
        search_page.search_product("T-shirt")

        assert search_page.has_results(), "Search should return results for 'T-shirt'"

    def test_search_invalid_product(self, page):
        """Test that searching for a non-existent product returns no results"""
        search_page = SearchPage(page)
        search_page.navigate()
        search_page.search_product("xyznonexistentproduct123")

        assert not search_page.has_results(), "Search should return no results for invalid product"

    def test_search_empty_query(self, page):
        """Test that an empty search still loads the products page"""
        search_page = SearchPage(page)
        search_page.navigate()
        search_page.search_product("")

        # Page should still be accessible
        assert page.url.__contains__("products"), "Should remain on products page"
