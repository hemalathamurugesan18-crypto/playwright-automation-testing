import pytest
from pages.login_page import LoginPage

# Test credentials - Replace with your own registered account on automationexercise.com
TEST_EMAIL = "hema18071996@gmail.com"
TEST_PASSWORD = "pt77p2F@bmGhwXQ"


class TestLogin:

    def test_valid_login(self, page):
        """Test that a valid user can log in successfully"""
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(TEST_EMAIL, TEST_PASSWORD)

        assert login_page.is_logged_in(), "User should be logged in after valid credentials"

    def test_invalid_login(self, page):
        """Test that invalid credentials show an error"""
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("wrong@email.com", "wrongpassword")

        assert not login_page.is_logged_in(), "User should NOT be logged in with invalid credentials"

    def test_logout(self, page):
        """Test that a logged-in user can log out"""
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(TEST_EMAIL, TEST_PASSWORD)

        assert login_page.is_logged_in(), "User should be logged in first"

        login_page.logout()

        assert login_page.is_logged_out(), "User should be logged out after clicking logout"
