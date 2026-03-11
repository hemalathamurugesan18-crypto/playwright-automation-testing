class LoginPage:
    URL = "https://automationexercise.com/login"

    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto(self.URL)

    def login(self, email, password):
        self.page.fill("input[data-qa='login-email']", email)
        self.page.fill("input[data-qa='login-password']", password)
        self.page.click("button[data-qa='login-button']")

    def logout(self):
        self.page.click("a[href='/logout']")

    def is_logged_in(self):
        return self.page.is_visible("a[href='/logout']")

    def is_logged_out(self):
        return self.page.is_visible("a[href='/login']")
