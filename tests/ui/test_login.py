import pytest
from playwright.sync_api import Page, expect

@pytest.mark.smoke
@pytest.mark.ui 

def test_valid_login_page(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    
    expect(page.locator(".title")).to_have_text("Products")
    
    