"""
Page Object for the Sony LIV video player on Android TV.

Covers starting playback (free preview), skipping the intro, revealing the
on-player controls, toggling subtitles, changing video quality, and checking
that parental control is enforced.

Note: several player controls open a submenu on the first click and confirm on
the second, which is why some actions deliberately click the same element
twice.
"""

import time

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from constants.remote_keys import KEYCODE_DPAD_CENTER, KEYCODE_DPAD_LEFT, KEYCODE_BACK, KEYCODE_DPAD_DOWN, KEYCODE_DPAD_RIGHT, KEYCODE_DPAD_UP, KEYCODE_ENTER



class PlayerPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def click_free_preview(self):
        """Start the free-preview playback for the opened title."""
        free_preview = self.driver.find_element(
            AppiumBy.ID,
            "com.sonyliv:id/first"
        )

        free_preview.click()

    def skip_intro(self):
        """Click the "Skip Intro" button once it appears."""
        skip_intro= self.wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.ID, "com.sonyliv:id/btnSkipIntro")
            )
        )

        skip_intro.click()

    def open_player_controls(self):
        """Reveal the on-screen player control bar.

        Press D-pad DOWN up to 3 times, stopping early once the
        "Subtitle & Audio" control is present (i.e. the control bar is showing).
        """
        for _ in range(3):

         try:
             # If this control exists, the bar is already visible -- stop.
             self.driver.find_element(
                 AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().text("Subtitle & Audio")'
             )
             break

         except:
             # Not visible yet: nudge DOWN to bring the control bar up.
             self.driver.press_keycode(KEYCODE_DPAD_DOWN)
             time.sleep(0.5)


    def enable_subtitle(self, language):
        """Open the Subtitle & Audio menu and select the given subtitle language.

        Args:
            language: subtitle language label to select, e.g. "English".
        """
        audio_and_subtitle_btn = self.wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().text("Subtitle & Audio")'
                )
            )
        )

        # First click focuses/opens, second click enters the menu.
        audio_and_subtitle_btn.click()
        audio_and_subtitle_btn.click()

        subtitle_option = self.wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.XPATH,
                f'//android.widget.TextView[@resource-id="com.sonyliv:id/tv_label" and @text="{language}"]'
                )
            )
        )
        subtitle_option.click()

    def change_video_quality(self, quality):
        """Open Settings > Video Quality > Advanced and select a quality preset.

        Args:
            quality: quality label to select, e.g. "720p".
        """
        settings_btn = self.wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().text("Settings")'
                )
            )
        )


        # Double click: open then enter (see class docstring).
        settings_btn.click()
        settings_btn.click()

        quality_btn = self.wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().text("Video Quality")'
                )
            )
        )

        quality_btn.click()

        advanced_settings_btn = self.wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().text("Advanced")'
                )
            )
        )
        advanced_settings_btn.click()
        advanced_settings_btn.click()

        quality_option = self.wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.XPATH,
                f'//android.widget.TextView[@resource-id="com.sonyliv:id/tv_label" and @text="{quality}"]'
                )
            )
        )

        quality_option.click()
        quality_option.click()

    def verify_parental_control(self):
        """Assert that the parental-control PIN screen is shown.

        Used by the Kids-profile test to confirm restricted content prompts for
        a parental PIN instead of playing.
        """
        parental_control_screen = self.wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.ID,
                'com.sonyliv:id/tv_parental_pin'
                )
            )
        )
        assert parental_control_screen.is_displayed(), "Parental Control option not found in player settings"
