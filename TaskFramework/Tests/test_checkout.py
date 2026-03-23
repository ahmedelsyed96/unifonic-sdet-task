from pageObjects.HomePage import HomePage
from pageObjects.CheckoutPage import CheckoutPage


def test_checkout(browser):
    home = HomePage(browser)
    checkout = CheckoutPage(browser)
# i just used this product to save time and test checkout functionality only.
    home.open("https://www.skoda-parts.com/spare-part/04e115561ac-oil-filter-1-0mpi-1-0tsi-1-5tsi-skoda-19639.html")
    home.accept_cookies()
    checkout.add_to_cart()
    checkout.proceed_checkout()
    assert "order" in browser.current_url.lower()

def test_order_count(browser):
    home = HomePage(browser)
    checkout = CheckoutPage(browser)
    home.open("https://www.skoda-parts.com/spare-part/04e115561ac-oil-filter-1-0mpi-1-0tsi-1-5tsi-skoda-19639.html")
    home.accept_cookies()
    checkout.add_to_cart()
    order_count = checkout.order_count()
    assert "1" in order_count