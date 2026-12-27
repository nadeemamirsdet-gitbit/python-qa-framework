# ------------------------------------------------------------
# UI tests for ParaBank login (through the real website)
# ------------------------------------------------------------

import pytest
from playwright.sync_api import Page, expect   # expect = checking tool that waits

# Our Page Objects
from pages.login_page import LoginPage
from pages.accounts_overview_page import AccountsOverviewPage

# Our test login values
from config.config import VALID_USERNAME, VALID_PASSWORD


# ---------- Test 1: the happy path (correct login) ----------
@pytest.mark.smoke
@pytest.mark.ui
def test_ui_valid_login_shows_accounts_overview(page: Page):

    # Create the Page Objects, giving each the browser tab
    login_page = LoginPage(page)
    overview_page = AccountsOverviewPage(page)

    # Steps a real user would take
    login_page.open()
    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    # Check: the Accounts Overview heading appears.
    # expect() keeps checking for up to 5 seconds,
    # so a slow page doesn't cause a false failure.
    expect(overview_page.heading).to_have_text("Accounts Overview")


# ---------- Test 2: a negative test (wrong password) ----------
@pytest.mark.regression
@pytest.mark.ui
def test_ui_login_with_wrong_password_shows_error(page: Page):

    login_page = LoginPage(page)

    login_page.open()
    login_page.login(VALID_USERNAME, "wrong_password")

    # Check: ParaBank shows its error message
    expect(login_page.error_message).to_have_text(
        "The username and password could not be verified."
    )