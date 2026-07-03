"""
End-to-end test cases for the Sony LIV Android TV app.

Each `test_*` function is a pytest test. They receive the `tv_driver` fixture
(defined in conftest.py) which provides a ready Appium session, and they drive
the app through the Page Objects in `pages/`.

Run with:  pytest -v
(An Appium server and a connected Android TV must be available -- see the
README and conftest.py.)
"""

import time

from conftest import tv_driver
from pages import home_page, profile_page
from pages import player_page
from pages.payment_page import PaymentPage
from pages.profile_page import ProfilePage
from pages.tv_login_page import TVLoginPage
from pages.web_activate_page import WebActivatePage
from pages.player_page import PlayerPage
from pages.search_page import SearchPage
from pages.home_page import HomePage


# --- Reference: full TV<->web activation login (kept for documentation) ---
# This mirrors the disabled flow in conftest.login_before_all. It shows how the
# TV activation code is captured and submitted on the website.
#
# def test_tv_login_activation(tv_driver, web_driver):
#
#     # -------- TV FLOW -------- #
#
#     tv_page = TVLoginPage(tv_driver)
#
#     tv_page.open_profile_and_settings()
#
#     activation_code = tv_page.fetch_activation_code()
#
#     # -------- WEB FLOW -------- #
#
#     web_page = WebActivatePage(web_driver)
#
#     web_page.open_activate_page()
#
#     web_page.enter_code_and_login(activation_code)
#
#     # wait for tv login sync
#     time.sleep(10)
#
#     print("Login Successful")
#     tv_page.profile_onboarding()
#     # tv_page.logout()

def test_media_playback_flow(tv_driver):
    """Search for a title, start the free preview, then exercise the player:
    skip intro, enable English subtitles, and switch quality to 720p."""

    search_page = SearchPage(tv_driver)

    player_page = PlayerPage(tv_driver)
    home_page= HomePage(tv_driver)

    print("\n===== SEARCH MEDIA FLOW STARTED =====")

    # -------- OPEN SEARCH -------- #

    home_page.open_nav_bar()
    home_page.nav_search()

    # -------- SEARCH CONTENT -------- #

    search_page.search_content("Maanaadu")

    # -------- CLICK FREE PREVIEW -------- #

    player_page.click_free_preview()

    print("Playback Started")

    time.sleep(10)

    # -------- SKIP INTRO -------- #

    player_page.skip_intro()

    print("Intro Skipped")

    time.sleep(5)

    # -------- ENABLE SUBTITLE -------- #

    player_page.open_player_controls()

    player_page.enable_subtitle("English")

    print("Subtitle Enabled")

    time.sleep(5)

    # -------- CHANGE VIDEO QUALITY -------- #
    player_page.open_player_controls()

    player_page.change_video_quality("720p")

    print("Video Quality Changed")

    time.sleep(5)

    print("===== PLAYBACK FLOW COMPLETED =====")


def test_subscribe_and_payment_flow(tv_driver):
    """Open "Subscribe Now" and verify the payment page loads with plan details."""
    home_page = HomePage(tv_driver)
    payment_page = PaymentPage(tv_driver)
    home_page.nav_subscribe_now()
    payment_page.verify_payment_page()

def test_switch_to_kids_profile(tv_driver):
    """Switch to the Kids profile and confirm restricted content triggers the
    parental-control PIN screen instead of playing."""
    home_page = HomePage(tv_driver)
    home_page.open_nav_bar()
    home_page.nav_profile_settings()
    profile_page = ProfilePage(tv_driver)
    profile_page.switch_to_kids_profile()
    home_page.nav_search()
    search_page = SearchPage(tv_driver)
    search_page.search_content("turbo")
    player_page = PlayerPage(tv_driver)
    player_page.click_free_preview()
    player_page.verify_parental_control()
