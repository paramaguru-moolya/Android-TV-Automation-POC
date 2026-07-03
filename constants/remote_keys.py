"""
Android key codes used to simulate an Android TV remote control.

On a TV there is no touch screen, so the tests navigate the UI by "pressing"
directional-pad (D-pad) buttons via `driver.press_keycode(...)`. Each value
below is the standard Android `KeyEvent` integer for that physical button.

Reference: https://developer.android.com/reference/android/view/KeyEvent
"""

KEYCODE_BACK = 4          # "Back" button
KEYCODE_DPAD_UP = 19      # D-pad: move focus up
KEYCODE_DPAD_DOWN = 20    # D-pad: move focus down
KEYCODE_DPAD_LEFT = 21    # D-pad: move focus left
KEYCODE_DPAD_RIGHT = 22   # D-pad: move focus right
KEYCODE_DPAD_CENTER = 23  # D-pad: "OK"/select the focused item
KEYCODE_ENTER = 66        # "Enter" (used like OK on some screens)
