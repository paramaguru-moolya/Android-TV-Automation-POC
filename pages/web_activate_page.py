"""
Page Object for the Sony LIV device-activation WEBSITE.

Unlike the other page objects (which drive the TV via Appium), this one drives
a desktop Chrome browser via Selenium. It performs the web half of the TV
activation flow: sign in and submit the activation code shown on the TV.
"""

import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class WebActivatePage:

    def __init__(self, driver):
        self.driver = driver
        # Explicit wait: poll for up to 30s for elements to appear/be clickable.
        self.wait = WebDriverWait(driver, 30)

    def enter_code_and_login(self, code):
        """Complete the website side of activation.

        Steps: pick the profile avatar, enter the login OTP, type the TV's
        activation `code`, and click "Activate TV".

        Args:
            code: the activation code read from the TV (see
                  TVLoginPage.fetch_activation_code).
        """
        # CLICK PROFILE AVATAR (first avatar image on the page)
        avatar = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "(//div[contains(@class,'avatar')]//img)[1]")
            )
        )

        avatar.click()
        print("Avatar Clicked")

        # WAIT FOR OTP INPUTS (one <input> per digit)
        otp_fields = self.wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, ".otpContainer input")
            )
        )

        # Placeholder test OTP -- replace with the OTP for your test account.
        otp_code = "1234"

        # Type each digit into its own input box.
        for i, digit in enumerate(otp_code):
            otp_fields[i].clear()
            otp_fields[i].send_keys(digit)

        print("OTP Entered")

        # WAIT FOR ACTIVATION INPUT, then type the TV's activation code.
        code_input = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".activationInput")
            )
        )

        code_input.clear()
        code_input.send_keys(code)

        print(f"Activation Code Entered : {code}")

        # CLICK ACTIVATE BUTTON to finish activating the TV.
        activate_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, '//button[text()="Activate TV"]')
            )
        )

        activate_btn.click()
        print("Activate TV Button Clicked")

        # Allow the backend a few seconds to sync activation to the TV.
        time.sleep(5)
