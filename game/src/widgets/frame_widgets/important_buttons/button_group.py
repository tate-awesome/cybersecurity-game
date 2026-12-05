from PySide6.QtWidgets import QHBoxLayout, QLabel
from ....app_core import Context
from ..overlay import Overlay
from ._base_button import ImportantButton
from .quick_choice import QuickChoice, align_labels

# Qt's "no maximum" widget size (QWIDGETSIZE_MAX, which PySide6 doesn't export)
QWIDGETSIZE_MAX = (1 << 24) - 1

# One titled block of a group: (header key - "menu_bar_headers_<key>", or None - , its buttons in order,
# a tuple of them being one row of buttons side by side). A QuickChoice is a labeled combo box in its place
Section = tuple[str | None, list[type[ImportantButton | QuickChoice] | tuple[type[ImportantButton], ...]]]


def offered_sections(context: Context, sections: list[Section]) -> list[Section]:
    '''
    The sections as they are right now - each with just its available
    buttons (see ImportantButton.is_available), and any rows or sections
    left empty dropped.
    '''
    def available(entry):
        if isinstance(entry, tuple):
            row = tuple(button_class for button_class in entry if button_class.is_available(context))
            return row or None
        return entry if entry.is_available(context) else None
    offered = [(header, [kept for kept in map(available, entries) if kept is not None]) for header, entries in sections]
    return [section for section in offered if section[1]]


class ButtonGroup(ImportantButton):
    '''
    Opens an overlay holding several important buttons, in titled sections
    (see MenuBar.MENU_BAR_GROUPS). Labeled "menu_bar_buttons_<group_key>",
    with the tooltip "menu_bar_tooltips_<group_key>".

    Like a menu, it closes as soon as one of its buttons is clicked - except
    buttons that open an overlay of their own, which opens on top of it.
    '''

    def __init__(self, context: Context, group_key: str, sections: list[Section]):
        super().__init__(context, f"menu_bar_buttons_{group_key}")
        self.setToolTip(context.labels.get(f"menu_bar_tooltips_{group_key}"))
        self.sections = sections
        self.overlay = Overlay(context.root, context, self, self.populate)

    def show_icon(self, icon: str, active_icon: str | None = None):
        '''Shows the group as just its icon - the overlay's ▾/▴ isn't in the icon font, so open or closed it keeps the icon.'''
        super().show_icon(icon, active_icon)
        self.overlay.closed_text = self.overlay.open_text = self.text()

    def populate(self, overlay: Overlay):
        for header, button_classes in self.sections:
            if header is not None:
                label = QLabel(self.context.labels.get(f"menu_bar_headers_{header}"))
                label.setFont(self.context.style.get_font("small"))
                overlay.layout().addWidget(label)
            for entry in button_classes:
                if isinstance(entry, tuple):
                    row = QHBoxLayout()
                    row.setSpacing(self.context.style.igap)
                    for button_class in entry:
                        row.addWidget(self.make_button(overlay, button_class), 1)
                    overlay.layout().addLayout(row)
                else:
                    overlay.layout().addWidget(self.make_button(overlay, entry))
        align_labels(overlay.findChildren(QuickChoice))

    def make_button(self, overlay: Overlay, button_class: type[ImportantButton | QuickChoice]) -> ImportantButton | QuickChoice:
        button = button_class(self.context)
        # A QuickChoice's combo box decides for itself whether a pick closes the overlay
        if isinstance(button, ImportantButton) and not button.property("opens_overlay"):
            # Close first, then act - an action that opens a dialog or
            # rebuilds the page shouldn't do it under an open popup
            button.clicked.disconnect()
            button.clicked.connect(lambda checked=False, button=button: (overlay.hide(), button.on_click()))
        return button
