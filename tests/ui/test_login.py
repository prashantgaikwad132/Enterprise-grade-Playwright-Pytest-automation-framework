from pages.login_page import LoginPage
from config.config import BASE_URL, USERNAME, PASSWORD

def test_login(page):

    page.goto(BASE_URL)

    login_page = LoginPage(page)

    login_page.login(USERNAME, PASSWORD)

    assert "inventory" in page.url
