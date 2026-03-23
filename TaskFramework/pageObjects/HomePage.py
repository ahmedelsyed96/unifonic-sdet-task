from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def accept_cookies(self):
        try:
            btn = self.wait.until(
                EC.element_to_be_clickable(
                    (By.ID, "cb-yes")
                )
            )
            btn.click()
        except:
            pass
    def open(self, url):
        self.driver.get(url)

    def search(self, text):
        search_box = self.wait.until(
            EC.visibility_of_element_located((By.ID, "LBautocomplete")))
        search_box.clear()
        search_box.send_keys(text)
        search_box.submit()


    def search_validation(self):
        title = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "title")))
        return title.text

    def get_results(self):
         try:
             return self.wait.until(
                 EC.presence_of_all_elements_located(
                     (By.XPATH, "//ul[@id='items']")
                 )
             )
         except:
             return []