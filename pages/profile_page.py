"""
Page Object for profile switching on the Android TV.

Currently covers switching to the "Kids" profile, which is used to verify that
parental controls apply to restricted content.
"""

import time

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from constants.remote_keys import KEYCODE_DPAD_CENTER, KEYCODE_DPAD_LEFT, KEYCODE_BACK, KEYCODE_DPAD_DOWN, KEYCODE_DPAD_RIGHT, KEYCODE_DPAD_UP, KEYCODE_ENTER



class ProfilePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def switch_to_kids_profile(self):
        """From the profile chooser, move focus to the Kids profile and select it.

        The Kids profile is assumed to be two positions to the right of the
        currently focused profile (D-pad RIGHT x2, then OK).
        """
        print("Switching to Kids profile...")
        time.sleep(5)  # Wait for profile settings to load
        self.driver.press_keycode(KEYCODE_DPAD_RIGHT)
        time.sleep(1)
        self.driver.press_keycode(KEYCODE_DPAD_RIGHT)
        time.sleep(1)
        self.driver.press_keycode(KEYCODE_DPAD_CENTER)
