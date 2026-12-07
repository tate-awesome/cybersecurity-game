from collections.abc import Callable

from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import QWidget


from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .. import Context

# Every keyboard shortcut the app has -> its default key sequence ("" =
# unbound), in the order the settings page's Keybinds tab lists them. All
# rebindable there, saved in preferences.json as "keybinds".
DEFAULT_KEYBINDS = {
    "pause_menu": "Esc",
    "help": "F1",
    "screenshot": "F2",
    "performance_overlay": "F3",
    "refresh": "F5",
    "fullscreen": "F11",
    "zoom_in": "Ctrl++",
    "zoom_out": "Ctrl+-",
    "zoom_reset": "",
    "find": "Ctrl+F",
    "developer_mode": "F12",
}
# Keybinds only developers are shown (on the Keybinds tab, and in the
# footer's list) - for tools a student never needs. They still work for anyone
DEVELOPER_KEYBINDS = ("find", "developer_mode")

# The keybinds that still work while a popup or modal window is in front
# (see KeyBinds.attach) - not the pause menu (Esc closes the window
# instead), find or refresh, which act on the page behind it
WINDOW_KEYBINDS = ("help", "screenshot", "performance_overlay", "fullscreen", "zoom_in", "zoom_out", "zoom_reset",
                   "developer_mode")

# Extra sequences bound alongside one - Ctrl + is Shift = on most keyboards,
# so Ctrl = (no Shift) works too
ALIASES = {"Ctrl++": ["Ctrl+="]}


class KeyBinds:
    '''
    Adds the app's keyboard shortcuts - every one rebindable (see
    DEFAULT_KEYBINDS) - and runs Router.quit() when the window is closed.

    Kept on the context (context.keybinds) - PySide drops a connection to a
    bound method once its object is garbage collected, so an unreferenced
    KeyBinds would leave every shortcut dead.
    '''

    def __init__(self, context: "Context"):
        '''
        Binds all events
        '''
        self.context = context
        self.root = context.root
        self.refresh = context.router.refresh
        self.quit = context.router.quit

        # context.router's pause menu, since deleting user data replaces the
        # context's other parts but not the router
        self.handlers = {
            "help": self.show_help,
            "refresh": self.refresh,
            "pause_menu": lambda: context.router.pause_menu.toggle(),
            "find": self.open_find_bar,
            "zoom_in": self.zoom_in,
            "zoom_out": self.zoom_out,
            "zoom_reset": self.zoom_reset,
            "fullscreen": self.toggle_fullscreen,
            "screenshot": self.save_screenshot,
            "performance_overlay": context.performance.toggle_overlay,
            "developer_mode": self.toggle_developer_mode,
        }
        self.shortcuts: dict[str, list[QShortcut]] = {action: [] for action in DEFAULT_KEYBINDS}
        self.load()

        # On close event - MainWindow (see app.py) calls root.on_close
        # instead of exposing a Qt virtual method to override here.
        self.root.on_close = self.quit

        # Whether the window starts fullscreen is App's to apply (see App.show_window)

    def _shortcut(self, sequence: str, handler) -> QShortcut:
        shortcut = QShortcut(QKeySequence(sequence), self.root)
        shortcut.activated.connect(handler)
        return shortcut

    def attach(self, window: QWidget, overrides: dict[str, Callable[[], object]] | None = None):
        '''
        Gives a popup or modal window the WINDOW_KEYBINDS, on their keys as
        they're bound now. The main window's shortcuts only work while it's
        the active window, and a modal one blocks them besides. overrides:
        an action's handler in this window instead of its usual one (the
        guide's Help closes it). Deleted along with the window.
        '''
        handlers = {**self.handlers, **(overrides or {})}
        for action in WINDOW_KEYBINDS:
            for shortcut in self.shortcuts[action]:
                QShortcut(shortcut.key(), window).activated.connect(handlers[action])

    # Rebinding
    def sequence(self, action: str) -> str:
        '''The action's key sequence, in portable text ("" when unbound).'''
        shortcuts = self.shortcuts[action]
        return shortcuts[0].key().toString() if shortcuts else ""

    def bind(self, action: str, sequence: str):
        for shortcut in self.shortcuts[action]:
            shortcut.setParent(None)
            shortcut.deleteLater()
        self.shortcuts[action] = []
        sequence = QKeySequence(sequence).toString()  # normalized, so the same keys always compare equal
        if not sequence:
            return
        for keys in [sequence, *ALIASES.get(sequence, [])]:
            self.shortcuts[action].append(self._shortcut(keys, self.handlers[action]))

    def rebind(self, action: str, sequence: str) -> list[str]:
        '''
        Binds and saves the action's keys. Any other action already on those
        keys is unbound (two shortcuts on one key would both stop working) -
        returns those actions.
        '''
        sequence = QKeySequence(sequence).toString()
        taken = [other for other in DEFAULT_KEYBINDS if other != action and sequence and self.sequence(other) == sequence]
        for other in taken:
            self.bind(other, "")
        self.bind(action, sequence)
        self.save()
        return taken

    def load(self):
        '''Binds every action to its saved keys - its default where none are saved.'''
        saved = self.context.preferences.get("keybinds")
        saved = {action: sequence for action, sequence in saved.items()
                 if action in DEFAULT_KEYBINDS and isinstance(sequence, str)} if isinstance(saved, dict) else {}
        taken = {QKeySequence(sequence).toString() for sequence in saved.values()}
        for action, default in DEFAULT_KEYBINDS.items():
            if action in saved:
                self.bind(action, saved[action])
            else:
                # An action added since the keys were saved - unbound if they already gave its default to another
                self.bind(action, "" if QKeySequence(default).toString() in taken else default)

    def reset(self):
        for action, default in DEFAULT_KEYBINDS.items():
            self.bind(action, default)
        self.save()

    def save(self):
        self.context.preferences.set("keybinds", {action: self.sequence(action) for action in DEFAULT_KEYBINDS})

    def describe(self) -> list[tuple[str, str]]:
        '''(keys as shown to the player, action) for every bound action.'''
        return [(QKeySequence(self.sequence(action)).toString(QKeySequence.SequenceFormat.NativeText), action)
                for action in DEFAULT_KEYBINDS if self.sequence(action)]

    # Help and find - the same as their buttons. Refresh (above) is the
    # router's, straight away - the Refresh button asks first, and resets a
    # workspace's layout too (see RefreshCurrentPage)
    def show_help(self):
        from ...widgets.frame_widgets.important_buttons import ShowHelpMessage
        ShowHelpMessage.show_help(self.context, self.root)

    def open_find_bar(self):
        '''Opens the current page's find bar, on a page that has one (see FindBar).'''
        find_bar = getattr(self.root.centralWidget(), "find_bar", None)
        if find_bar is not None:
            find_bar.open_bar()

    # Screenshot
    def save_screenshot(self):
        '''A picture of the window, saved to user_data/screenshots (see screenshot.py).'''
        from ...widgets.frame_widgets.screenshot import save_screenshot
        save_screenshot(self.context)

    # Fullscreen
    def set_fullscreen(self, enabled: bool, save: bool = False):
        if save:
            self.context.preferences.set("fullscreen", enabled)
        self.root.set_fullscreen(enabled)

    def toggle_fullscreen(self):
        self.set_fullscreen(not self.root.isFullScreen(), save=True)

    # Developer mode
    def toggle_developer_mode(self):
        '''Switches developer mode (see Preferences.is_developer) - rebuilt, so menu bars and settings follow it.'''
        preferences = self.context.preferences
        preferences.set("is_developer", 0 if preferences.is_developer() else 1)
        self.refresh()

    # Zoom - context.style, not a copy, since deleting user data replaces it
    def zoom_in(self, event=None):
        style = self.context.style
        next_index = style.ui_scales.index(int(style.ui_scale)) + 1
        if next_index >= len(style.ui_scales):
            return
        style.ui_scale = float(style.ui_scales[next_index])
        self.refresh()


    def zoom_out(self, event=None):
        style = self.context.style
        next_index = style.ui_scales.index(int(style.ui_scale)) - 1
        if next_index < 0:
            return
        style.ui_scale = float(style.ui_scales[next_index])
        self.refresh()


    def zoom_reset(self, event=None):
        self.context.style.ui_scale = 100.0
        self.refresh()
