# ------------------------------------------------------------
# login_page.py: Page Object for ParaBank's login form
# ------------------------------------------------------------
# Everything about the login form lives HERE:
#   - how to FIND each element (locators)
#   - what a user can DO on it (actions)
# If ParaBank changes the form, we fix this ONE file only.

from config.config import BASE_URL   # the website address from config.py


class LoginPage:

    # __init__ runs when a test creates the page object:
    #   login_page = LoginPage(page)
    # "page" is the browser tab that pytest-playwright gives the test.
    def __init__(self, page):

        # Keep the browser tab so the methods below can use it
        self.page = page

        # ----- Locators: how to FIND each element -----
        # input[name='username'] means:
        #   "the <input> element whose name attribute is 'username'"
        self.username_box = page.locator("input[name='username']")
        self.password_box = page.locator("input[name='password']")

        # The button's visible label is "Log In"
        self.login_button = page.locator("input[value='Log In']")

        # The red error text shown when a login fails
        self.error_message = page.locator("p.error")

    # ----- Actions: what a user can DO here -----

    def open(self):
        # Go to ParaBank's home page, where the login form is
        self.page.goto(f"{BASE_URL}/index.htm")

    def login(self, username, password):
        # Type the username, type the password, click Log In
        self.username_box.fill(username)
        self.password_box.fill(password)
        self.login_button.click()