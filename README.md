# Android-TV-Automation-POC

A proof-of-concept automation framework for testing the **Sony LIV** app on
**Android TV**, plus the companion **device-activation website**.

It combines two automation stacks in a single [pytest](https://docs.pytest.org)
suite:

| Target | Tooling | Why |
| --- | --- | --- |
| Sony LIV app on Android TV | [Appium](https://appium.io) (UiAutomator2 driver) | Drive the 10-foot TV UI with a virtual remote (D-pad key codes). |
| Sony LIV device-activation site | [Selenium](https://www.selenium.dev) + Chrome | Enter the code shown on the TV to activate the device. |

The tests are written using the **Page Object Model (POM)**: each screen is a
class in [pages/](pages/) that exposes readable, high-level actions, so the
tests in [tests/](tests/) stay easy to follow.

---

## Project layout

```
.
├── conftest.py              # Shared pytest fixtures (TV + web drivers, login flow)
├── pytest.ini               # pytest config (adds project root to import path)
├── requirements.txt         # Python dependencies
├── constants/
│   └── remote_keys.py       # Android remote (D-pad) key codes
├── pages/                   # Page Objects (one per screen)
│   ├── home_page.py         # Home / left navigation bar
│   ├── tv_login_page.py     # TV activation-code + onboarding + logout
│   ├── web_activate_page.py # Website side of activation (Selenium)
│   ├── search_page.py       # Search a title and open a result
│   ├── player_page.py       # Playback: subtitles, quality, parental control
│   ├── payment_page.py      # Subscribe / payment screen checks
│   └── profile_page.py      # Switch to the Kids profile
├── tests/
│   └── test_android_tv.py   # End-to-end test cases
└── utils/
    └── remote.py            # (reserved) shared helpers
```

## Prerequisites

- **Python 3.9+** (developed against 3.14)
- **Node.js + Appium server** running locally on `http://127.0.0.1:4723`
  with the `uiautomator2` driver installed.
- **Android SDK platform-tools** (`adb`) on your `PATH`.
- An **Android TV** (physical or emulator) running the Sony LIV app,
  reachable over adb on the network.
- **Google Chrome** installed (only needed for the web-activation flow).

## Setup

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Connect to your Android TV over adb
adb connect <your-tv-ip>:5555
adb devices                      # confirm the device is listed
```

### Configure your device

The TV address is **not hard-coded**. Set it via an environment variable so no
personal/network detail lives in the repo:

```bash
export ANDROID_TV_UDID="<your-tv-ip>:5555"
```

If unset, the suite falls back to the placeholder `<ANDROID_TV_IP>:5555`, which
will not connect until you provide a real value.

> **macOS note:** [conftest.py](conftest.py) points Chrome at the default macOS
> path. On Windows/Linux, update `chrome_options.binary_location` accordingly.

## Running the tests

```bash
# Start the Appium server in a separate terminal first:
appium

# Then run the suite:
pytest -v
```

With [allure-pytest](https://allurereport.org) installed you can also capture
Allure results:

```bash
pytest --alluredir=my_allure_results
allure serve my_allure_results
```

## Test cases

| Test | What it verifies |
| --- | --- |
| `test_media_playback_flow` | Search a title, start free preview, skip intro, enable subtitles, change video quality. |
| `test_subscribe_and_payment_flow` | "Subscribe Now" opens the payment page with plan/amount details. |
| `test_switch_to_kids_profile` | Kids profile enforces parental-control PIN on restricted content. |

## Notes for new developers

- **Locators live in the Page Objects, not the tests.** If the app UI changes,
  update the relevant class in [pages/](pages/).
- **TV navigation uses remote key codes** (see
  [constants/remote_keys.py](constants/remote_keys.py)) because there is no
  touch input — actions "press" D-pad directions and OK.
- **OTP/PIN values (`1234`) are placeholders** for a test account. Replace them
  with your own test credentials; never commit real ones.
- The end-to-end **activation login is currently disabled** in
  [conftest.py](conftest.py) (the app is assumed to be signed in). The full
  flow is preserved as comments so it can be re-enabled.
