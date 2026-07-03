"""
Page Object for the Android TV login / device-activation flow.

On a TV you cannot easily type a username and password, so Sony LIV uses a
"device activation" flow:
  1. The TV shows a short activation code.
  2. The user enters that code on the Sony LIV website (see WebActivatePage).
  3. The TV then signs in and shows profile onboarding.

This class also covers post-login profile onboarding and logout.
"""

import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages import home_page
from constants.remote_keys import (
    KEYCODE_DPAD_CENTER,
    KEYCODE_DPAD_LEFT,
    KEYCODE_BACK,
    KEYCODE_DPAD_DOWN,
    KEYCODE_DPAD_RIGHT,
    KEYCODE_DPAD_UP,
    KEYCODE_ENTER
)



class TVLoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)
        # Reused for its nav-bar helper during logout.
        self.home_page = home_page.HomePage(self.driver)

    def open_nav_bar(self):
        """Reveal the left navigation bar by pressing D-pad LEFT until the
        user-name element is visible (same technique as HomePage)."""
        for _ in range(8):

            elements = self.driver.find_elements(
                AppiumBy.ID,
                "com.sonyliv:id/textUserName"
            )

            if elements and elements[0].is_displayed():
                break

            self.driver.press_keycode(KEYCODE_DPAD_LEFT)
            time.sleep(1)

    def open_profile_settings(self):
        """Open the nav bar and click into Profile & Settings."""
        self.open_nav_bar()

        profile_settings_btn = self.wait.until(
            EC.presence_of_element_located(
                (AppiumBy.ID, "com.sonyliv:id/textUserName")
            )
        )

        profile_settings_btn.click()

    def fetch_activation_code(self):
        """Read and return the activation code currently displayed on the TV.

        This code is what gets typed into the website to activate the device.
        """
        code_element = self.wait.until(
            EC.visibility_of_element_located(
                (
                    AppiumBy.ID,
                    "com.sonyliv:id/tvSignInActivateCode"
                )
            )
        )

        code = code_element.text

        print(f"Activation Code : {code}")

        return code

    def profile_onboarding(self):
        """Complete the first-run profile setup after a successful login:
        select a profile, enter its PIN, and accept the terms."""
        self.wait.until(
            EC.presence_of_element_located(
                (AppiumBy.ID, "com.sonyliv:id/select_prof")
            )
        )

        # Select the focused profile.
        self.driver.press_keycode(KEYCODE_DPAD_CENTER)

        # "1234" is a placeholder test PIN -- replace with your test
        # account's PIN if it differs.
        self.wait.until(
            EC.presence_of_element_located(
                (AppiumBy.CLASS_NAME, "android.widget.EditText")
            )
        ).send_keys("1234")

        # Accept the terms / continue.
        self.wait.until(
            EC.presence_of_element_located(
                (AppiumBy.ID, "com.sonyliv:id/btn_agree")
            )).click()

    def logout(self):
        """Navigate to Profile & Settings and select the Logout action.

        The Logout item is reached by moving the D-pad DOWN a fixed number of
        times, then confirming twice (menu item + confirmation dialog).
        """
        self.home_page.open_nav_bar()
        self.wait.until(
            EC.presence_of_element_located(
                (AppiumBy.XPATH, "//android.widget.TextView[@text='Profile & Settings']")
            )
        )
        # Move focus down to the Logout entry (7 rows below the top).
        for _ in range(7):
            self.driver.press_keycode(KEYCODE_DPAD_DOWN)
            time.sleep(0.8)

        self.driver.press_keycode(KEYCODE_DPAD_CENTER)  # select Logout
        time.sleep(3)
        self.driver.press_keycode(KEYCODE_DPAD_CENTER)  # confirm in the dialog
