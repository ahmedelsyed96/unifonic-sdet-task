class BaseClass:

    def verifyLinkPresence(self, text, driver):
        links = driver.find_elements("tag name", "a")
        for link in links:
            if text in link.text:
                return True
        return False