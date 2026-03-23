from pageObjects.HomePage import HomePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_search_list(browser):
    home = HomePage(browser)

    home.open("https://www.skoda-parts.com/online-store.html")
    home.accept_cookies()
    home.search("octa")
    results = home.get_results()
    assert len(results) > 0

def test_search_title(browser):
    home = HomePage(browser)
    home.open("https://www.skoda-parts.com/online-store.html")
    home.accept_cookies()
    home.search("octa")
    search_result = home.search_validation()
    assert "octa" in search_result.lower()

def test_search_empty(browser):
    home = HomePage(browser)

    home.open("https://www.skoda-parts.com/online-store.html")
    home.accept_cookies()
    home.search(" ")
    assert "search" not in browser.current_url.lower()

def test_search_invalid(browser):
    home = HomePage(browser)

    home.open("https://www.skoda-parts.com/online-store.html")
    home.accept_cookies()
    home.search("zzzzzzzz")

    results = home.get_results()

    assert len(results) == 0