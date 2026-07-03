"""
Page Object for the Sony LIV search screen on Android TV.

Types a query into the search box and opens the first "Top Results" match.
"""

import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from constants.remote_keys import KEYCODE_DPAD_LEFT
from pages import home_page


class SearchPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)
        self.home_page = home_page.HomePage(self.driver)

    def search_content(self, content_name):
        """Search for a title and open its first result.

        Args:
            content_name: the text to search for, e.g. "Maanaadu".
        """
        # Type the query into the on-screen search field.
        search_box = self.driver.find_element(
            AppiumBy.ID,
            "com.sonyliv:id/editSearch"
        )

        search_box.send_keys(content_name)

        time.sleep(5)  # Wait for search results to load
        # Open the first tile under the "Top Results" row.
        first_result = self.wait.until(
            EC.presence_of_element_located(
                (AppiumBy.XPATH, '//androidx.recyclerview.widget.RecyclerView[@content-desc="Top Results"]/android.widget.FrameLayout')
            )
        )
        first_result.click()
