"""
Page Object for the Sony LIV Android TV home screen.

Page Object Model (POM): each screen of the app is represented by a class that
exposes high-level actions (methods). Tests call these methods instead of
touching Appium locators directly, which keeps tests readable and locators in
one place.
"""

import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from constants.remote_keys import (
    KEYCODE_DPAD_LEFT,
)


class HomePage:

    def __init__(self, driver):
        self.driver = driver
        # Shared explicit wait: poll for up to 30s for a condition to be met.
        self.wait = WebDriverWait(driver, 30)

    def open_nav_bar(self):
        """Reveal the left-hand navigation bar.

        The nav bar slides in from the left. We press D-pad LEFT repeatedly
        (up to 8 times) and stop as soon as the user-name element becomes
        visible, which indicates the bar is fully open.
        """
        for _ in range(8):

            elements = self.driver.find_elements(
                AppiumBy.ID,
                "com.sonyliv:id/textUserName"
            )

            # Nav bar is open once the profile name is on screen.
            if elements and elements[0].is_displayed():
                break

            self.driver.press_keycode(KEYCODE_DPAD_LEFT)
            time.sleep(1)

    def nav_search(self):
        """Open the nav bar and click the "Search" entry."""
        self.open_nav_bar()
        search_btn = self.wait.until(
        EC.presence_of_element_located(
            (AppiumBy.XPATH, "//android.widget.TextView[@resource-id='com.sonyliv:id/menu_text' and @text='Search']")
            )
        )

        search_btn.click()

    def nav_subscribe_now(self):
        """Open the nav bar and click the "Subscribe Now" entry."""
        self.open_nav_bar()
        subscribe_now_btn = self.wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Subscribe Now")')
            )
        )

        subscribe_now_btn.click()

    def nav_profile_settings(self):
        """Open the nav bar and click the profile / settings entry
        (the element that shows the current user name)."""
        self.open_nav_bar()
        profile_settings_btn = self.wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ID, "com.sonyliv:id/textUserName")
        )
    )

        profile_settings_btn.click()
