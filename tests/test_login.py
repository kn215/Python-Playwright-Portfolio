from pages.login_page import LoginPage
from playwright.sync_api import expect

def test_successful_login(page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user", "secret_sauce")

    # Assert correct URL is reached after login
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_invalid_login(page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("wrong_user", "wrong_pass")

    expect(page.get_by_text("Epic sadface: Username and password do not match")).to_be_visible()

def test_wrong_password(page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user", "wrong_pass")

    expect(page.get_by_text("Epic sadface: Username and password do not match")).to_be_visible()