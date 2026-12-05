import html
import socket
import threading
import time
from collections.abc import Callable

from PySide6.QtCore import QEvent, QObject, QPoint, Qt, QTimer
from PySide6.QtGui import QColor, QFont, QFontMetrics, QKeySequence
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QGridLayout, QHBoxLayout, QHeaderView, QLabel,
                               QLayout, QLineEdit, QMainWindow, QPushButton, QTableWidget, QTableWidgetItem, QVBoxLayout,
                               QWidget)

from ...app_core import Context
from ...app_core.context.keybinds import DEFAULT_KEYBINDS, DEVELOPER_KEYBINDS
from ...app_core.version import BuildInfo
from ...network.hardware import Wifi
from ..modal import ButtonModal
from .important_buttons import DEBUG_TOOLS, DEVELOPER_MARK, ImportantButton, OpenProjectRepository, ReportAnIssue

# Seconds between the footer's updates, and how many updates apart the
# slower readings are taken
TICK_MS = 1000
WIFI_EVERY = 3  # the IP address too
# How long a Copy button says "Copied", and how long after a change a
# modal is filled again (a process stopping, the window going fullscreen)
COPIED_MS = 1500
SETTLE_MS = 300
# The most recent statuses the session modal lists (see fill_session)
HISTORY_ROWS = 500
DOT = "⬤"


class _Quiet:
    '''
    Stands in for the Buffer for the footer's own Wifi: it only reads the
    current and saved networks, and a reading that can't be taken (no
    Wi-Fi device, service not running) just shows as "not connected" -
    not a status console message every few seconds.
    '''
    def put(self, *args, **kwargs):
        pass


class _FollowResize(QObject):
    '''Calls back whenever the window resizes - the footer isn't in a layout, so it moves itself.'''
    def __init__(self, window: QMainWindow, callback):
        super().__init__(window)
        self.callback = callback
        window.installEventFilter(self)

    def eventFilter(self, watched, event):
        if event.type() == QEvent.Type.Resize:
            self.callback()
        return False


def clear_layout(layout: QLayout):
    '''Empties a layout, its nested layouts too, deleting their widgets.'''
    while layout.count():
        item = layout.takeAt(0)
        if item.widget() is not None:
            item.widget().deleteLater()
        elif item.layout() is not None:
            clear_layout(item.layout())
            item.layout().deleteLater()


class FooterModal(ButtonModal):
    '''
    What a footer item opens: cards laid out like the action cards - one
    per thing, its name as a bold header (with a status dot where it means
    something, and its one action pinned to the right), its values in
    read-only entries below, so they can be selected and copied but not
    changed. Labels stay labels; values go in entries.

    Filled by fill(modal) - and filled again by refill, after something
    in it changed (a process stopped, the zoom moved).
    '''

    def __init__(self, context: Context, title: str, fill: "Callable[[FooterModal], None]"):
        super().__init__(context, title)
        self.fill_func = fill
        # Its cards' buttons (see action) - switched off while a change they made applies (see hold_actions)
        self.actions: list[QPushButton] = []
        # Cards a step apart; inside a card, rows half that (see card)
        self.body.setSpacing(self.style.igap)
        self.fill_func(self)

    def show(self):
        super().show()
        # Again once it's styled - a theme's button rules (bold text, say)
        # only reach its buttons as it shows, and can make them wider
        QTimer.singleShot(0, self, lambda: self.shrink_to_contents(self.middle()))

    def refill(self, middle: QPoint | None = None):
        '''
        Filled again, and resized around middle - where its middle was
        before the change that called for it (a page rebuild, for a zoom,
        can grow it from the top left first). Its middle now, without.
        '''
        if middle is None:
            middle = self.middle()
        clear_layout(self.body)
        self.actions.clear()
        self.fill_func(self)
        # Once the old cards are really gone (deleteLater), or they'd still count toward its size
        QTimer.singleShot(0, self, lambda: self.shrink_to_contents(middle))

    def middle(self) -> QPoint:
        '''Its middle, exactly - QRect.center() is a pixel up and left of it, which repeated refills would drift by.'''
        geometry = self.geometry()
        return QPoint(geometry.x() + geometry.width() // 2, geometry.y() + geometry.height() // 2)

    def shrink_to_contents(self, middle: QPoint):
        '''Resized to its new contents around middle, so it stays where it was - over its dimming, kept on top.'''
        self.layout().activate()
        screen = self.screen().availableGeometry()
        width = min(self.sizeHint().width(), screen.width())
        height = min(max(self.sizeHint().height(), self.minimumSizeHint().height()), screen.height())
        self.resize(width, height)
        # What it came to - it doesn't go below its minimum size (see PopupWindow.MIN_WIDTH)
        width, height = self.width(), self.height()
        x, y = middle.x() - width // 2, middle.y() - height // 2
        self.move(max(screen.left(), min(x, screen.right() - width)), max(screen.top(), min(y, screen.bottom() - height)))
        self.keep_dimming()

    # Building blocks
    def font(self, bold: bool = False) -> QFont:
        font = QFont(self.style.get_font())
        font.setBold(bold)
        return font

    def card(self, title: str | None = None, dot: str | None = None, action: QWidget | None = None,
             into: QLayout | None = None) -> QVBoxLayout:
        '''
        A card - into the body, or into, a row of columns (see columns) -
        with title as its bold header, a status dot of that tone before it
        (see Style.set_tone) and action on the header's right. Returns the
        card's column, for its entries.
        '''
        frame = QFrame()
        self.style.set_material(frame, "card")
        column = QVBoxLayout(frame)
        gap = self.style.igap
        column.setContentsMargins(gap, gap, gap, gap)
        column.setSpacing(self.style.cgap * 2)
        if title is not None or action is not None:
            header = QHBoxLayout()
            header.setSpacing(gap // 2)
            if dot is not None:
                mark = QLabel(DOT)
                mark.setFont(self.style.get_font("small"))
                self.style.set_tone(mark, dot)
                header.addWidget(mark)
            text = QLabel(title or "")
            text.setFont(self.font(bold=True))
            header.addWidget(text, 1)
            if action is not None:
                header.addWidget(action)
            column.addLayout(header)
        if into is not None:
            into.addWidget(frame, 1, Qt.AlignmentFlag.AlignTop)
        else:
            self.body.addWidget(frame)
        return column

    def columns(self) -> QHBoxLayout:
        '''A row of cards side by side.'''
        row = QHBoxLayout()
        row.setSpacing(self.style.igap)
        self.body.addLayout(row)
        return row

    def entry(self, value: str) -> QLineEdit:
        '''A value, read only - wide enough to show it whole.'''
        entry = QLineEdit(value)
        entry.setReadOnly(True)
        entry.setFont(self.font())
        entry.setMinimumWidth(max(160, entry.fontMetrics().horizontalAdvance(value) + 24))
        entry.setCursorPosition(0)
        return entry

    def entries(self, column: QVBoxLayout, values: list[str]):
        '''Values side by side in a card, as an action card's targets are.'''
        row = QHBoxLayout()
        row.setSpacing(self.style.igap)
        for value in values:
            row.addWidget(self.entry(value))
        column.addLayout(row)

    def fields(self, column: QVBoxLayout, rows: list[tuple[str, str]]) -> list[QLineEdit]:
        '''Labeled values in a card with several: each label beside its entry. Returns the entries, in order.'''
        grid = QGridLayout()
        grid.setHorizontalSpacing(self.style.igap * 2)
        grid.setVerticalSpacing(self.style.cgap * 2)
        entries = []
        for row, (name, value) in enumerate(rows):
            grid.addWidget(self.text(name, muted=True), row, 0)
            entries.append(self.entry(value))
            grid.addWidget(entries[-1], row, 1)
        column.addLayout(grid)
        return entries

    def text(self, text: str, muted: bool = False, bold: bool = False) -> QLabel:
        label = QLabel(text)
        label.setTextFormat(Qt.TextFormat.PlainText)
        label.setFont(self.font(bold))
        label.setWordWrap(True)
        if muted:
            self.style.set_tone(label, "muted")
        return label

    def note(self, text: str, into: QLayout | None = None):
        '''A muted line under the cards (or in one) - what's worth knowing about them.'''
        (into if into is not None else self.body).addWidget(self.text(text, muted=True))

    def action(self, text: str, clicked: Callable[[], None], enabled: bool = True, tooltip: str | None = None) -> QPushButton:
        '''A card's button.'''
        button = QPushButton(text)
        button.setFont(self.font())
        button.clicked.connect(lambda checked=False: clicked())
        button.setEnabled(enabled)
        if tooltip:
            button.setToolTip(tooltip)
        self.actions.append(button)
        return button

    def hold_actions(self):
        '''
        Switches its cards' buttons off until it's filled again (see refill) -
        while a change applies, so clicks don't pile up behind it (each zoom
        rebuilds the page).
        '''
        for button in self.actions:
            button.setEnabled(False)

    def copy_action(self, value: str) -> QPushButton:
        '''Copies value - saying so for a moment.'''
        labels = self.context.labels
        button = self.action(labels.get("footer_copy"), lambda: None)

        def copy():
            QApplication.clipboard().setText(value)
            button.setText(labels.get("footer_copied"))
            QTimer.singleShot(COPIED_MS, button, lambda: button.setText(labels.get("footer_copy")))
        button.clicked.connect(lambda checked=False: copy())
        return button


class Footer(QFrame):
    '''
    The bar along the bottom of the window, on every page. It belongs to
    the main window rather than to a page, so it stays put while pages
    change - Router calls page_changed after each page is built (a zoom
    change rebuilds the page, so that's when its font follows). Its
    colors follow the theme by themselves (see sheet) - its background is
    the theme's "footer" material, as see-through as the theme makes it.

    It floats over the bottom of the page rather than sitting below it,
    and each page gets that much more bottom margin so nothing of its own
    is covered - only its background runs underneath, which is what a
    see-through footer shows.

    Left, your situation: where you are, the Wi-Fi network and whether
    it's home or the device, this computer's IP address, and the processes
    running, by name. Right, the app: Keybinds, zoom, fullscreen, session
    time, developer mode (only while it's on), and the app's name and
    version.

    Every item but developer mode is a button, shaded on hover like any
    button, opening a modal with more - and what can be done about it
    (see FooterModal and the fill_* methods).

    It keeps its own slow timer, since each page's AnimationManager is
    torn down with the page. Every reading is cheap: Wi-Fi and the IP
    address are asked every few seconds, not every frame.
    '''

    def __init__(self, root: QMainWindow, context: Context):
        super().__init__(root)
        self.root = root
        self.context = context
        self.style = context.style
        self.labels = context.labels
        self.setObjectName(f"_footer_{id(self)}")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.row = QHBoxLayout(self)
        self.row.setContentsMargins(0, 0, 0, 0)
        self.row.setSpacing(0)
        self.held = False  # see hold
        self._placer = _FollowResize(root, self.place)

        self.build = BuildInfo(context.paths.assets)
        self.wifi = Wifi(_Quiet(), context)
        self.ssid: str | None = None
        # The running and version items' texts, in full and short - the short
        # ones only shown when the bar's too narrow for the full ones (see fit)
        self.texts: dict[QPushButton, tuple[str, str]] = {}
        # Whether anything's running - the item's in the accent color while it is
        self.anything_running = False
        # Set while the footer's own Wifi switches to the home network (see connect_home)
        self.connecting_home = False
        self.address: str | None = None
        self.updates = 0
        # The network the app started on - the Wi-Fi form's default home
        # network until one's saved (see WifiForm.default_home)
        self.startup_ssid = self.wifi.get_current_ssid()
        from ... import STARTED
        self.started = STARTED
        self.started_clock = time.time() - (time.perf_counter() - STARTED)

        self.location = self._item("history_title", self.fill_history)
        self.wifi_label = self._item("wifi_title", self.fill_wifi)
        self.ip = self._item("address_title", self.fill_address)
        self.running = self._item("running_title", self.fill_running)
        self.row.addStretch()
        self.developer = self._item("developer_title", self.fill_developer)
        self.keybinds = self._item("keybinds_title", self.fill_keybinds)
        self.zoom = self._item("zoom_title", self.fill_zoom)
        self.fullscreen = self._item("fullscreen_title", self.fill_fullscreen)
        self.session = self._item("session_title", self.fill_session)
        self.version = self._item(None, self.fill_version)
        # The debug tool running now, from the DEV modal (see run_tool)
        self.tool: ImportantButton | None = None

        self.timer = QTimer(self)
        self.timer.setInterval(TICK_MS)
        self.timer.timeout.connect(self.update_live)
        self.timer.start()

        context.style.live_style(self, self.sheet)
        self.page_changed()

    def _item(self, title: str | None, fill: "Callable[[FooterModal], None]") -> QPushButton:
        '''
        The next button along the bar - opening a FooterModal titled by the
        footer label title (the window's title, with None), filled by fill.
        '''
        button = QPushButton()
        button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        button.clicked.connect(lambda checked=False: self.open_modal(title, fill))
        self.row.addWidget(button)
        return button

    def open_modal(self, title: str | None, fill: "Callable[[FooterModal], None]"):
        FooterModal(self.context, self.label(title) if title else self.root.windowTitle(), fill).show()

    def label(self, key: str) -> str:
        return self.labels.get(f"footer_{key}")

    # Placement
    def place(self):
        '''Along the bottom of the window, above the page.'''
        self.fit()
        height = self.sizeHint().height()
        self.setGeometry(0, self.root.height() - height, self.root.width(), height)
        # Made after the window was shown, so it starts hidden - and not
        # shown before the first page, which it comes in with (see App)
        if self.context.router.current_frame is not None and not self.held:
            self.show()
            self.raise_()

    def hold(self):
        '''Hidden until release() - while the first page waits to come in (see App.hold_first_page).'''
        self.held = True
        self.hide()

    def release(self):
        self.held = False
        self.place()

    def pad_page(self):
        '''
        Gives the page showing now enough extra bottom margin that the
        footer covers none of its content. Once per page - a page is
        built fresh on every show, refresh included.
        '''
        page = self.root.centralWidget()
        if page is None or page.property("footer_padded"):
            return
        margins = page.contentsMargins()
        page.setContentsMargins(margins.left(), margins.top(), margins.right(),
                                margins.bottom() + self.sizeHint().height())
        page.setProperty("footer_padded", True)

    # Updates
    def page_changed(self):
        '''After every page build: the theme, zoom and labels may have changed with it.'''
        self.restyle()
        self.place()
        self.pad_page()
        set_text(self.keybinds, self.label("keybinds"))
        self.update_location()
        self.update_developer()
        self.update_ip()
        self.update_live()

    def restyle(self):
        style = self.style
        size = max(6, round(12 * style.ui_scale / 100.0))
        self.setFont(QFont("Arial", size))
        for widget in self.findChildren(QWidget):
            widget.setFont(self.font())
        self.setStyleSheet(self.sheet())
        for button in self.findChildren(QPushButton):
            self.style_item(button)

    def style_item(self, button: QPushButton):
        accent = (button is self.running and self.anything_running) or button is self.developer
        button.setStyleSheet(self.button_sheet(accent=accent, first=button is self.location))

    def faint(self) -> str:
        '''The line between items: the text color, mostly see-through.'''
        faint = QColor(self.style.color("text"))
        faint.setAlpha(70)
        return faint.name(QColor.NameFormat.HexArgb)

    def sheet(self) -> str:
        style = self.style
        text = style.color("text")
        faint = self.faint()
        name = self.objectName()
        background = f"background-color: {style.css('footer')}; border-top: 1px solid {faint};"
        return (f"QFrame#{name} {{ {background} }}"
                f" QFrame#{name} QLabel {{ color: {text}; background: transparent;"
                f" padding: 2px {style.igap}px; border: none; border-left: 1px solid {faint}; }}")

    def button_sheet(self, accent: bool = False, first: bool = False) -> str:
        '''
        A footer button's own look: plain text like the rest of the bar,
        shaded with the theme's button materials while hovered and pressed
        - its own sheet, so the theme's button rules (and lift, see
        Style.is_plain_button) leave it alone.
        '''
        style = self.style
        color = style.color("accent") if accent else style.color("text")
        weight = "bold" if accent else "normal"
        divider = "none" if first else f"1px solid {self.faint()}"
        return (f"QPushButton {{ color: {color}; background: transparent; font-weight: {weight};"
                f" padding: 2px {style.igap}px; margin: 0px; min-height: 0px; border: none; border-radius: 0px;"
                f" border-left: {divider}; text-align: left; }}"
                f" QPushButton:hover {{ background-color: {style.css('button_hover')};"
                f" color: {style.color('button_hover_text')}; }}"
                f" QPushButton:pressed {{ background-color: {style.css('button')}; color: {style.color('button_text')}; }}")

    def update_live(self):
        '''Every second: the readings that change by themselves.'''
        self.update_session()
        self.update_running()
        self.update_display()  # fullscreen changes without a rebuild (F11)
        if self.updates % WIFI_EVERY == 0:
            self.update_wifi()
            self.update_ip()
        self.update_version()
        self.fit()
        self.updates += 1

    def fit(self):
        '''
        The running and version items in full if the whole bar fits the
        window - or else short, the running processes as a count and the
        version without the app's name (both in full in their modals).
        '''
        metrics = self.fontMetrics()
        items = [widget for widget in self.findChildren(QWidget) if widget.parent() is self and not widget.isHidden()]
        need = sum(widget.sizeHint().width() for widget in items)
        for button, (full, _) in self.texts.items():
            if not button.isHidden():
                need += metrics.horizontalAdvance(full) - metrics.horizontalAdvance(button.text())
        short = need > self.root.width()
        for button, (full, brief) in self.texts.items():
            set_text(button, brief if short else full)

    # Location
    def page_name(self, key: str) -> str:
        return self.context.router.page_name(key)

    def update_location(self):
        router = self.context.router
        stack = router.navigation_stack
        current = stack[-1] if stack else (router.current_page or "")
        set_text(self.location, self.page_name(current))

    def fill_history(self, modal: FooterModal):
        '''
        The page history as a timeline out from here, like a browser's:
        the current page, then the pages Back goes through and the ones
        Forward goes through side by side - nearest first in both, so each
        runs away from where you are. Every other page is a button to it.
        '''
        router = self.context.router
        stack = router.navigation_stack
        current = stack[-1] if stack else (router.current_page or "")
        modal.card(self.label("history_current")).addWidget(modal.entry(self.page_name(current)))
        row = modal.columns()
        for title, keys, go in (("history_previous", list(reversed(stack[:-1])), router.go_back_to),
                                ("history_next", list(reversed(router.forward_stack)), router.go_forward_to)):
            column = modal.card(self.label(title), into=row)
            if not keys:
                modal.note(self.label("history_none"), into=column)
            for key in keys:
                column.addWidget(modal.action(self.page_name(key), lambda key=key, go=go: self.go_to(modal, go, key)))

    @staticmethod
    def go_to(modal: FooterModal, go: Callable[[str], None], key: str):
        '''Closes modal, then goes to the page - after the click, which the page change would otherwise be inside.'''
        modal.accept()
        QTimer.singleShot(0, lambda: go(key))

    # Wi-Fi
    def page_wifi(self) -> Wifi | None:
        '''This page's own Wi-Fi process (the Wi-Fi form's), if it has one.'''
        for process in self.context.process_manager.processes.values():
            if isinstance(process, Wifi):
                return process
        return None

    def busy_wifi(self) -> bool:
        '''
        Whether the Wi-Fi is switching networks - the page's form, or the
        footer itself (see connect_home). The OS Wi-Fi APIs are left alone
        meanwhile (on Linux they can't be used from two threads at once -
        see WifiBaseClass.start), and the last reading stands.
        '''
        page_wifi = self.page_wifi()
        return self.connecting_home or (page_wifi is not None and page_wifi._connecting)

    def update_wifi(self):
        if not self.busy_wifi():
            self.ssid = self.wifi.get_current_ssid()
        home, device = self.wifi_roles()
        if self.connecting_home:
            set_text(self.wifi_label, f"{self.label('wifi')}: {self.label('wifi_connecting_home')}")
            return
        name = self.ssid if self.ssid is not None else self.label("wifi_none")
        text = f"{self.label('wifi')}: {name}"
        if Wifi._equal_ci(self.ssid, home):
            text += f" · {self.label('wifi_home')}"
        elif Wifi._matches(self.ssid, device):
            text += f" · {self.label('wifi_device')}"
        set_text(self.wifi_label, text)

    def fill_wifi(self, modal: FooterModal):
        '''
        The network now, the home network (with a button back to it) and
        the device, as the Wi-Fi form has them.
        '''
        home, device = self.wifi_roles()
        unset = self.label("wifi_unset")
        connected = modal.card(self.label("wifi_current"), dot="good" if self.ssid else "muted")
        connected.addWidget(modal.entry(self.ssid or self.label("wifi_none")))

        reason = self.home_unavailable_reason()
        connect = modal.action(self.label("wifi_connect_home"), lambda: (modal.accept(), self.connect_home()),
                               reason is None, reason)
        modal.card(self.label("wifi_home_network"), action=connect).addWidget(modal.entry(home or unset))
        modal.card(self.label("wifi_device_name")).addWidget(modal.entry(device or unset))

    def home_unavailable_reason(self) -> str | None:
        '''Why Connect to Home Network can't be done right now - None if it can.'''
        home, _ = self.wifi_roles()
        if home is None:
            return self.label("tooltips_wifi_home_unset")
        if Wifi._equal_ci(self.ssid, home):
            return self.label("tooltips_wifi_already_home")
        if self.busy_wifi():
            return self.label("tooltips_wifi_busy")
        return None

    def connect_home(self):
        '''
        Switches to the home network: through the page's Wi-Fi form, if it
        has one on the device (so the form shows it), or else the footer's
        own Wifi, on a thread of its own - switching can take a while. Also
        Quick Settings' (see ConnectToHomeNetwork).
        '''
        if self.home_unavailable_reason() is not None:
            return
        home, _ = self.wifi_roles()
        page_wifi = self.page_wifi()
        if page_wifi is not None and page_wifi.is_running():
            page_wifi.stop()
            return
        self.connecting_home = True
        self.update_wifi()

        def switch():
            try:
                self.wifi.connect_to_saved_wifi(home)
            finally:
                self.connecting_home = False  # the next reading picks up the new network
        threading.Thread(target=switch, daemon=True).start()

    def wifi_roles(self) -> tuple[str | None, str | None]:
        '''
        The home network and the device name, as the Wi-Fi form has them -
        saved in preferences, with the startup network standing in for an
        unsaved home (unless it's the device). See WifiForm.default_home.
        '''
        preferences = self.context.preferences
        device = preferences.get("wifi_device") or None
        home = preferences.get("wifi_home") or None
        if home is None and not Wifi._matches(self.startup_ssid, device):
            home = self.startup_ssid
        return home, device

    # IP address
    def update_ip(self):
        '''This computer's IPv4 address on the network it reaches others through - "no address" with no network.'''
        self.address = local_ip()
        set_text(self.ip, f"{self.label('ip')}: {self.address or self.label('ip_none')}")

    def fill_address(self, modal: FooterModal):
        '''The IP and MAC addresses, each with a Copy button, and the adapter they're on.'''
        if self.address is None:
            modal.note(self.label("address_none"))
            return
        interface = interface_of(self.address)
        name, mac = interface if interface is not None else (None, None)
        modal.card(self.label("address_ip"), action=modal.copy_action(self.address)).addWidget(modal.entry(self.address))
        if mac:
            modal.card(self.label("address_mac"), action=modal.copy_action(mac)).addWidget(modal.entry(mac))
        if name:
            modal.card(self.label("address_adapter")).addWidget(modal.entry(name))

    # Processes running
    def running_processes(self) -> list[tuple[str, object]]:
        '''
        (name, process) for each of the page's processes running (or
        starting) - by its form's name. Not the Wi-Fi switch, which the
        network item shows.
        '''
        running = []
        for key, process in self.context.process_manager.processes.items():
            if isinstance(process, Wifi) or not (process.is_running() or process.is_starting()):
                continue
            try:
                name = self.labels.get(f"hacking_forms_{key}")
            except KeyError:
                name = key.replace("_", " ").title()
            running.append((name, process))
        return running

    def update_running(self):
        '''The processes running, by name, in the accent color - or "nothing", in the plain one.'''
        names = [name for name, _ in self.running_processes()]
        if names:
            full = f"{DOT} {self.label('running')}: {', '.join(names)}"
            brief = f"{DOT} {self.label('running')}: {len(names)}"
        else:
            full = brief = f"{self.label('running')}: {self.label('running_nothing')}"
        self.texts[self.running] = (full, brief)
        if self.running.text() not in self.texts[self.running]:
            set_text(self.running, full)
        if self.anything_running != bool(names):
            self.anything_running = bool(names)
            self.style_item(self.running)

    def fill_running(self, modal: FooterModal):
        '''A card for each process running - what it's running on, and a Stop button.'''
        running = self.running_processes()
        if not running:
            modal.note(self.label("running_none"))
        for name, process in running:
            stop = modal.action(self.label("stop"), lambda process=process: self.stop_process(modal, process),
                                process.can_stop())
            column = modal.card(name, dot="warning" if process.is_starting() else "good", action=stop)
            targets = process.shown_targets()
            if targets:
                modal.entries(column, targets)
        modal.note(self.label("running_note"))

    def stop_process(self, modal: FooterModal, process):
        '''Stops it as its form's Stop button would - the form follows by itself - then fills the modal again.'''
        process.stop()
        QTimer.singleShot(SETTLE_MS, modal, lambda: (self.update_running(), modal.refill()))

    # Keybinds
    def fill_keybinds(self, modal: FooterModal):
        '''
        Every keybind a student would use and its keys, as they're bound
        now, in the settings page's order - not the unbound ones or the
        developer ones (see DEVELOPER_KEYBINDS). Read only, with a button
        to where they're changed.
        '''
        keybinds = self.context.keybinds
        settings = modal.action(self.label("keybinds_settings"), lambda: self.open_keybinds_settings(modal))
        rows = []
        for action in DEFAULT_KEYBINDS:
            sequence = keybinds.sequence(action)
            if action in DEVELOPER_KEYBINDS or not sequence:
                continue
            keys = QKeySequence(sequence).toString(QKeySequence.SequenceFormat.NativeText)
            rows.append((self.labels.get(f"settings_page_rows_keybind_{action}"), keys))
        modal.fields(modal.card(self.label("keybinds_shortcuts"), action=settings), rows)

    def open_keybinds_settings(self, modal: FooterModal):
        from ...pages.settings import SettingsPage  # here - pages import this package
        modal.accept()
        QTimer.singleShot(0, lambda: SettingsPage.open_tab(self.context, "keybinds"))

    # Zoom and fullscreen
    def update_display(self):
        set_text(self.zoom, f"{self.label('zoom')} {self.style.ui_scale:.0f}%")
        set_text(self.fullscreen, self.label("fullscreen_on" if self.root.isFullScreen() else "fullscreen_off"))

    def keys_for(self, *actions: str) -> str:
        '''The keys bound to these keybinds now, for a note - "unbound" for one without.'''
        keybinds = self.context.keybinds
        parts = []
        for action in actions:
            sequence = keybinds.sequence(action)
            keys = QKeySequence(sequence).toString(QKeySequence.SequenceFormat.NativeText) if sequence else self.label("keybinds_unbound")
            parts.append(f"{self.labels.get(f'settings_page_rows_keybind_{action}')}: {keys}")
        return " · ".join(parts)

    def fill_zoom(self, modal: FooterModal):
        '''The zoom, a step at a time or back to 100% - the same as its keybinds.'''
        keybinds = self.context.keybinds
        column = modal.card(self.label("zoom_card"))
        row = QHBoxLayout()
        row.setSpacing(modal.style.igap)
        row.addWidget(modal.entry(f"{self.style.ui_scale:.0f}%"), 1)
        for text, change in (("zoom_out", keybinds.zoom_out), ("zoom_in", keybinds.zoom_in),
                             ("zoom_reset", keybinds.zoom_reset)):
            row.addWidget(modal.action(self.label(text), lambda change=change: self.display_changed(modal, change)))
        column.addLayout(row)

    def fill_fullscreen(self, modal: FooterModal):
        '''Fullscreen, switched on or off - the same as its keybind.'''
        on = self.root.isFullScreen()
        switch = modal.action(self.label("fullscreen_turn_off" if on else "fullscreen_turn_on"),
                              lambda: self.display_changed(modal, self.context.keybinds.toggle_fullscreen))
        column = modal.card(self.label("fullscreen_card"), dot="good" if on else "muted", action=switch)
        column.addWidget(modal.entry(self.label("on" if on else "off")))
        modal.note(self.keys_for("fullscreen"))

    def display_changed(self, modal: FooterModal, change: Callable[[], None]):
        '''Applies a display change - after the click, as zoom rebuilds the page - then fills the modal again.'''
        middle = modal.middle()
        modal.hold_actions()

        def apply():
            change()
            self.update_display()
            QTimer.singleShot(SETTLE_MS, modal, lambda: modal.refill(middle))
        QTimer.singleShot(0, apply)

    # Session time
    def session_length(self) -> str:
        seconds = int(time.perf_counter() - self.started)
        hours, rest = divmod(seconds, 3600)
        minutes, seconds = divmod(rest, 60)
        return f"{hours}:{minutes:02}:{seconds:02}"

    def update_session(self):
        set_text(self.session, f"{self.label('session')} {self.session_length()}")

    def fill_session(self, modal: FooterModal):
        '''
        When the session started and how long it's been (counting up while
        it's open) - and its action
        history: every status the network actions have put out this
        session (see StatusBuffer), newest first, the most recent
        HISTORY_ROWS of them.
        '''
        started = time.strftime("%H:%M:%S", time.localtime(self.started_clock))
        _, length = modal.fields(modal.card(self.label("session_card")),
                                 [(self.label("session_started"), started), (self.label("session_length"), self.session_length())])
        # Its own timer, so it goes with the entry
        ticker = QTimer(length)
        ticker.setInterval(TICK_MS)
        ticker.timeout.connect(lambda: set_text(length, self.session_length()))
        ticker.start()

        history = modal.card(self.label("session_history"))
        statuses = self.context.buffer.status.statuses_after(0)[-HISTORY_ROWS:]
        if not statuses:
            modal.note(self.label("session_history_none"), into=history)
            return
        table = QTableWidget(len(statuses), 3)
        table.setHorizontalHeaderLabels([self.label("session_time"), self.label("session_action"), self.label("session_message")])
        table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        table.verticalHeader().setVisible(False)
        table.setWordWrap(False)
        table.setFont(modal.font())
        header = table.horizontalHeader()
        header.setFont(modal.font(bold=True))
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        for row, status in enumerate(reversed(statuses)):
            action = self.action_name(status.hack)
            if status.kind != "status":
                action += f" ({self.label(f'session_kind_{status.kind}')})"
            for column, text in enumerate((time.strftime("%H:%M:%S", time.localtime(status.time)), action, status.status)):
                item = QTableWidgetItem(text)
                item.setToolTip(text)
                table.setItem(row, column, item)
        table.setMinimumSize(640, 320)
        history.addWidget(table)

    def action_name(self, source: str) -> str:
        '''A status's network action by its form's name ("arp" -> "ARP Spoof") - or the source itself, title-cased.'''
        try:
            return self.labels.get(f"hacking_forms_{source}")
        except KeyError:
            return source.replace("_", " ").title()

    # Developer mode
    def update_developer(self):
        '''DEV while developer mode is on, and Label Keys while debug labels are - hidden while neither is.'''
        parts = []
        if self.context.preferences.is_developer():
            parts.append(f"{DEVELOPER_MARK} {self.label('developer')}")
        if self.labels.is_debug():
            parts.append(self.label("debug_labels"))
        set_text(self.developer, " · ".join(parts))
        self.developer.setVisible(bool(parts))

    def fill_developer(self, modal: FooterModal):
        '''
        Developer mode and debug labels, as they are - and the debug tools
        (see DEBUG_TOOLS) available here, two to a row. Debug labels on
        outside developer mode only offer turning them off.
        '''
        developer = self.context.preferences.is_developer()
        mode = modal.card(self.label("developer_mode"), dot="good" if developer else "muted")
        mode.addWidget(modal.entry(self.label("developer_mode_on" if developer else "developer_mode_off")))
        if self.labels.is_debug():
            modal.note(self.label("tooltips_debug_labels"))

        tools = [tool for tool in DEBUG_TOOLS if (developer or tool.__name__ == "ToggleDebugLabels") and tool.is_available(self.context)]
        if not tools:
            return
        column = modal.card(self.label("developer_tools"))
        grid = QGridLayout()
        grid.setSpacing(modal.style.igap)
        for index, tool in enumerate(tools):
            button = tool(self.context)
            button.setFont(modal.font())
            # Room for its text even in a theme with bold buttons, whose size hints don't count the bold
            bold = QFontMetrics(modal.font(bold=True))
            button.setMinimumWidth(bold.horizontalAdvance(button.text()) + modal.style.igap * 4)
            if not button.property("opens_overlay"):
                # Run with the modal closed - see run_tool
                button.clicked.disconnect()
                button.clicked.connect(lambda checked=False, tool=tool: self.run_tool(modal, tool))
            grid.addWidget(button, index // 2, index % 2)
        column.addLayout(grid)
        modal.note(self.label("tooltips_developer"))

    def run_tool(self, modal: FooterModal, tool: type[ImportantButton]):
        '''
        Closes modal, then runs a debug tool - from a hidden button of the
        footer's, which outlives the modal: a tool's own dialogs are
        parented to its button's window, and a page change or rebuild
        shouldn't happen under the modal.
        '''
        modal.accept()

        def run():
            if self.tool is not None:
                self.tool.deleteLater()
            self.tool = tool(self.context)
            self.tool.setParent(self)
            self.tool.hide()
            self.tool.on_click()
            self.update_developer()
        QTimer.singleShot(0, run)

    # Version
    def update_version(self):
        '''The app's name and version, so it's always on screen - with the commit it was built from, if known.'''
        build = self.build
        version = f"v{build.version}"
        if build.commit is not None:
            version += f" · {build.commit}{'*' if build.dirty else ''}"
        full = f"{self.root.windowTitle()} {version}".strip()
        self.texts[self.version] = (full, version)
        if self.version.text() not in self.texts[self.version]:
            set_text(self.version, full)

    def fill_version(self, modal: FooterModal):
        '''The version, commit, branch and build time - and buttons to the source code and to report an issue.'''
        build = self.build
        rows = [(self.label("version_version"), build.version)]
        if build.commit is not None:
            commit = build.commit
            if build.dirty:
                commit += f" ({self.label('version_dirty')})"
            rows.append((self.label("version_commit"), commit))
        if build.branch:
            rows.append((self.label("version_branch"), build.branch))
        if build.built:
            rows.append((self.label("version_built"), build.built))
        modal.fields(modal.card(self.label("version_card")), rows)
        links = modal.card(self.label("version_links"))
        row = QHBoxLayout()
        row.setSpacing(modal.style.igap)
        for link in (OpenProjectRepository(self.context), ReportAnIssue(self.context)):
            link.setFont(modal.font())
            row.addWidget(link)
        links.addLayout(row)


def local_ip() -> str | None:
    '''
    This computer's IPv4 address on the route out to other networks - or
    None with no network. A UDP socket "connects" without sending anything,
    which is enough for the OS to pick the address it would send from. On
    a network with no route out (a lab access point, say), the host's own
    addresses instead - the first that isn't loopback or self-assigned.
    '''
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
            probe.connect(("10.255.255.255", 1))
            candidates = [probe.getsockname()[0]]
    except OSError:
        try:
            candidates = socket.gethostbyname_ex(socket.gethostname())[2]
        except OSError:
            return None
    return next((address for address in candidates if not address.startswith(("0.", "127.", "169.254."))), None)


def interface_of(address: str) -> tuple[str, str | None] | None:
    '''The (name, MAC) of the interface with this address, as scapy knows it - None if it doesn't.'''
    from scapy.all import conf
    for interface in conf.ifaces.values():
        if interface.ip == address:
            return interface.description or interface.name, interface.mac or None
    return None


def set_text(label: QLabel | QPushButton, text: str) -> bool:
    '''Sets an item's text only if it changed (a change relays out the bar) - returns whether it did.'''
    if label.text() == text:
        return False
    label.setText(text)
    return True


def tooltip(lines: list[str]) -> str:
    '''Lines as a rich-text tooltip, escaped - network and page names are never markup.'''
    return "<qt>" + "<br>".join(html.escape(line).replace("  ", "&nbsp;&nbsp;") for line in lines) + "</qt>"
