# ------------------------------------------------------------
# accounts_overview_page.py: Page Object for "Accounts Overview"
# ------------------------------------------------------------
# This is the page ParaBank shows right after a successful login.


class AccountsOverviewPage:

    def __init__(self, page):
        self.page = page

        # The page heading.
        # "#showOverview h1.title" means:
        #   "inside the element with id 'showOverview',
        #    find the <h1> heading with the class 'title'"
        # We need the "#showOverview" part because this page has a
        # SECOND hidden h1.title (an error heading). Without it,
        # Playwright would find two headings and refuse to guess.
        self.heading = page.locator("#showOverview h1.title")