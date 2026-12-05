from PySide6.QtCore import QTimer

from ._base_button import ImportantButton

# How long it waits for the menu it was clicked in to leave the screen (see Overlay.SCREENSHOT_DELAY_MS)
DELAY_MS = 150


class CopyScreenshot(ImportantButton):
    '''A picture of the window - modals and overlays included - to the clipboard, a moment after the click (see screenshot.py).'''
    LABEL = "menu_bar_buttons_copy_screenshot"
    TOOLTIP = "menu_bar_tooltips_copy_screenshot"

    def on_click(self):
        from ..screenshot import copy_screenshot
        context = self.context
        QTimer.singleShot(DELAY_MS, context.root, lambda: copy_screenshot(context))
