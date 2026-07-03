"""
Pytest fixtures shared across the whole test suite.

`conftest.py` is auto-discovered by pytest, so every fixture defined here is
available to any test without an explicit import.

This project drives TWO targets at the same time:

  * The Sony LIV app running on an Android TV  -> automated with Appium
    (UiAutomator2 driver).
  * A desktop Chrome browser                   -> automated with Selenium.

Both are needed because activating the TV app requires entering a code shown
on the TV into the Sony LIV website ("device activation" flow).

Environment prerequisites (a new developer must have these running/installed):
  * An Appium server listening on http://127.0.0.1:4723
  * An Android TV reachable over adb (see ANDROID_TV_UDID below)
  * Google Chrome installed (path configured in the `web_driver` fixture)
"""

import os
import time

import pytest

# --- Appium / Android TV automation ---
from appium import webdriver
from appium.options.android import UiAutomator2Options

# --- Selenium / desktop browser automation ---
from selenium import webdriver as selenium_webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

# Auto-downloads a ChromeDriver binary that matches the installed Chrome.
from webdriver_manager.chrome import ChromeDriverManager

# Page Objects used by the login/activation fixture below.
from pages.home_page import HomePage
from pages.tv_login_page import TVLoginPage
from pages.web_activate_page import WebActivatePage


# ---------------- TV DRIVER ---------------- #

@pytest.fixture(scope="session")
def tv_driver():
    """Start one Appium session for the Android TV and reuse it for the
    whole test run (scope="session"), then quit it at the end."""

    options = UiAutomator2Options()

    # --- Target device / platform description ---
    options.platform_name = "Android"
    options.device_name = "AndroidTV"
    options.platform_version = "11"

    # Device address for adb-over-network in the form "IP:PORT".
    # Kept out of source control: set ANDROID_TV_UDID to your own TV, e.g.
    # "192.168.x.x:5555". Discover it with `adb devices` after
    # `adb connect <tv-ip>:5555`.
    options.udid = os.getenv("ANDROID_TV_UDID", "<ANDROID_TV_IP>:5555")

    options.automation_name = "UiAutomator2"

    # Session/reset behaviour:
    #   no_reset=False   -> clear app state at session start
    #   full_reset=False -> do NOT uninstall/reinstall the app
    options.no_reset = False
    options.full_reset = False

    # Keep the session alive for up to 5 min between commands (long waits/sleeps).
    options.new_command_timeout = 300

    # Connect to the locally running Appium server.
    driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )

    # Launch the Sony LIV app using the Android "monkey" tool. The
    # LEANBACK_LAUNCHER category starts the TV (10-foot UI) variant.
    driver.execute_script(
        "mobile: shell",
        {
            "command": "monkey",
            "args": [
                "-p",
                "com.sonyliv",  # Sony LIV Android package name
                "-c",
                "android.intent.category.LEANBACK_LAUNCHER",
                "1"
            ]
        }
    )

    # Give the app time to cold-start and render its landing screen.
    time.sleep(10)

    # Hand the driver to the tests; teardown resumes after they finish.
    yield driver

    driver.quit()


# ---------------- WEB DRIVER ---------------- #

@pytest.fixture(scope="session")
def web_driver():
    """Start one Selenium Chrome session for the device-activation website and
    reuse it for the whole test run, then quit it at the end."""

    chrome_options = Options()

    # macOS default location of the Chrome executable.
    # On Windows/Linux this path differs -- adjust if Chrome lives elsewhere.
    chrome_options.binary_location = (
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    )

    # Open the window maximised so elements are not hidden off-screen.
    chrome_options.add_argument("--start-maximized")

    # Flags that make Chrome behave in an automation/headless-friendly way.
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")

    # Allow WebDriver to talk to Chrome regardless of origin.
    chrome_options.add_argument("--remote-allow-origins=*")

    # Use a dedicated, throwaway Chrome profile directory so the test starts
    # from a clean, logged-out state and does not touch the real user profile.
    chrome_options.add_argument("--user-data-dir=/tmp/sony-profile")

    # Alternative to the profile above: a private/incognito window.
    # chrome_options.add_argument("--incognito")

    # webdriver-manager fetches the matching ChromeDriver automatically.
    service = Service(
        ChromeDriverManager().install()
    )

    driver = selenium_webdriver.Chrome(
        service=service,
        options=chrome_options
    )

    # Let the browser finish launching before navigating.
    time.sleep(3)

    # Open the Sony LIV device-activation page directly.
    driver.get("https://www.sonyliv.com/device/activate")

    time.sleep(2)

    yield driver

    driver.quit()

# ---------------- BEFORE ALL LOGIN ---------------- #

@pytest.fixture(scope="session", autouse=True)
def login_before_all(tv_driver, web_driver):
    """Runs automatically once per session (autouse=True) BEFORE any test.

    The full TV<->web activation login is currently commented out (the app is
    assumed to already be signed in), but the intended flow is preserved below
    so it can be re-enabled. Re-enabling it also requires depending on both the
    `tv_driver` and `web_driver` fixtures, which is why they are requested here.
    """

    print("\n===== LOGIN FLOW STARTED =====")

    # --- Intended end-to-end activation flow (disabled) ---
    # tv_page = TVLoginPage(tv_driver)

    # # OPEN NAV BAR
    # tv_page.open_nav_bar()
    # tv_page.open_profile_settings()

    # # FETCH ACTIVATION CODE shown on the TV
    # activation_code = tv_page.fetch_activation_code()

    # print(f"\nActivation Code : {activation_code}")

    # # ---------------- OPEN WEB ---------------- #

    # web_page = WebActivatePage(web_driver)

    # # web_page.open_activate_page()

    # time.sleep(5)

    # # ENTER CODE + LOGIN on the website to activate the TV
    # web_page.enter_code_and_login(activation_code)

    # print("\nWaiting for TV Sync...")
    # time.sleep(5)

    # # PROFILE ONBOARDING on the TV after activation
    # tv_page.profile_onboarding()

    print("\n===== LOGIN SUCCESSFUL =====")

    # Yield control to the test session; teardown runs afterwards.
    yield

    # ---------------- AFTER ALL TESTS ---------------- #

    # --- Intended logout/teardown (disabled) ---
    # print("\n===== LOGOUT STARTED =====")

    # tv_page.open_nav_bar()

    # tv_page.logout()

    # print("\n===== LOGOUT COMPLETED =====")

    print("\n===== TEST SESSION COMPLETED =====")
