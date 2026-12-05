'''
Pictures of the app's window as it looks on screen - everything over it
too (modals, overlays, toasts), which grabbing the window widget alone
leaves out. Copied to the clipboard (see CopyScreenshot), or saved to
user_data/screenshots (the Screenshot keybind, F2 by default).
'''
import time

from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QApplication

from ...app_core import Context


def grab_window(context: Context) -> QPixmap:
    '''What's on screen where the main window is.'''
    root = context.root
    screen = root.screen()
    frame = root.frameGeometry()
    origin = screen.geometry().topLeft()
    return screen.grabWindow(0, frame.x() - origin.x(), frame.y() - origin.y(), frame.width(), frame.height())


def copy_screenshot(context: Context):
    QApplication.clipboard().setPixmap(grab_window(context))
    context.buffer.put("screenshot", context.labels.get("screenshot_copied"))


def save_screenshot(context: Context):
    '''Saves one to user_data/screenshots, named by the time it was taken - and says where.'''
    folder = context.paths.user_screenshots
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / time.strftime("screenshot_%Y-%m-%d_%H-%M-%S.png")
    number = 2
    while path.exists():  # two in the same second
        path = folder / time.strftime(f"screenshot_%Y-%m-%d_%H-%M-%S_{number}.png")
        number += 1
    if grab_window(context).save(str(path)):
        context.paths.lower_permissions(path)
        context.buffer.put("screenshot", context.labels.get("screenshot_saved").format(
            path=path.relative_to(context.paths.root).as_posix()))
    else:
        context.buffer.put("screenshot", context.labels.get("screenshot_failed"))
