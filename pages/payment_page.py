"""
Page Object for the Sony LIV subscription / payment screen on Android TV.

Verifies that after choosing a plan the payment page loads and shows the
package/amount details.
"""

import time

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from constants.remote_keys import KEYCODE_DPAD_CENTER, KEYCODE_DPAD_LEFT, KEYCODE_BACK, KEYCODE_DPAD_DOWN, KEYCODE_DPAD_RIGHT, KEYCODE_DPAD_UP, KEYCODE_ENTER



class PaymentPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def verify_payment_page(self):
        """Click through to the payment screen and assert it loaded correctly.

        Asserts:
          * the payment detail layout is present, and
          * the package/amount label is displayed.
        """
        # Click the first button on the plan screen to proceed to payment.
        pay_btn= self.wait.until(
            EC.presence_of_element_located(
                (AppiumBy.CLASS_NAME, "android.widget.Button")
            )
        )
        pay_btn.click()

        # The payment detail container should now be present.
        assert self.wait.until(
            EC.presence_of_element_located(
                (AppiumBy.ID, "com.sonyliv:id/paymentDetailMainLayout")
            )        ), "Payment page did not load successfully"

        # The package/amount label should be visible to the user.
        assert self.driver.find_element(
            AppiumBy.ID, "com.sonyliv:id/textview_PackageName"
        ).is_displayed(), "Amount not displayed on payment page"
