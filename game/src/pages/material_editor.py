from collections.abc import Callable
from typing import ClassVar

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor
from PySide6.QtWidgets import QColorDialog, QDialog, QHBoxLayout, QPushButton, QScrollArea, QVBoxLayout, QWidget

from ..app_core import Context
from ..app_core.context.themes import BUTTON_KINDS, DATA_MATERIALS, INK_MATERIALS, MATERIALS, MAX_BUTTON_RADIUS
from ..widgets.modal import PopupWindow
from .settings import SettingsPage


class MaterialEditor:
    '''
    The material editor's rows: each material's color, and its opacity if
    the theme allows transparency, for the mode being edited. Mixed into
    something that has style, slider, new_tab and section like a
    SettingsPage's (see MaterialEditorPopup).
    '''

    def build_materials_tab(self):
        '''
        Every material for the mode being edited: surfaces with their
        opacity (if the theme allows transparency), each kind of button -
        its corners and its own materials - then text and lines.
        '''
        style = self.style
        editable = style.is_editable()
        tab = self.new_tab("materials")
        kinds = {kind: [kind, f"{kind}_hover", f"{kind}_border", f"{kind}_text", f"{kind}_hover_text"] for kind in BUTTON_KINDS}
        in_kinds = {name for names in kinds.values() for name in names}
        self.material_rows(self.section(tab, "materials"), [name for name in MATERIALS if name not in INK_MATERIALS and name not in in_kinds])
        for kind, names in kinds.items():
            section = self.section(tab, f"{kind}s")
            radius = self.slider(style.button_radius(kind), 0, MAX_BUTTON_RADIUS, "px",
                                 lambda value, kind=kind: style.set_button_radius(kind, value))
            radius.setEnabled(editable)
            section.row("material_editor_rows_button_radius", radius, "material_editor_row_notes_button_radius")
            self.material_rows(section, names)
        self.material_rows(self.section(tab, "ink_materials"),
                           [name for name in INK_MATERIALS if name not in in_kinds and name not in DATA_MATERIALS])
        self.material_rows(self.section(tab, "data_materials"), list(DATA_MATERIALS))

    def material_rows(self, section: "SettingsSection", names: list[str]):
        '''A row in section for each named material, in the mode being edited.'''
        style = self.style
        mode = style.current_theme.partition("_")[0]
        for name in names:
            with_opacity = style.allows_transparency() and name not in INK_MATERIALS
            control = self.material_control(name, style.theme_materials()[name][mode], with_opacity)
            control.setEnabled(style.is_editable())
            section.row(f"theme_materials_{name}", control, f"theme_materials_notes_{name}")

    def material_control(self, name: str, entry: dict, with_opacity: bool) -> QWidget:
        '''A material's color - click it to pick another - and, with_opacity, how solid it is.'''
        row = QWidget()
        layout = QHBoxLayout(row)
        layout.setContentsMargins(0, 0, 0, 0)
        swatch = QPushButton()
        swatch.setFont(self.style.get_font("mono"))
        swatch.setObjectName(f"_swatch_{id(swatch)}")
        self.paint_swatch(swatch, entry["color"])
        swatch.clicked.connect(lambda checked=False: self.pick_color(swatch, lambda color: self.style.set_material_value(name, color=color)))
        layout.addWidget(swatch, 1)
        if with_opacity:
            layout.addWidget(self.slider(round(entry["opacity"] * 100), 0, 100, "%",
                                         lambda value: self.style.set_material_value(name, opacity=value / 100)), 1)
        return row

    @staticmethod
    def paint_swatch(swatch: QPushButton, color: str):
        '''The button showing a material's color: filled with it, its hex code on it in black or white, whichever reads.'''
        text = "#000000" if QColor(color).lightnessF() > 0.55 else "#ffffff"
        swatch.setText(color)
        swatch.setStyleSheet(f"QPushButton#{swatch.objectName()} {{ background-color: {color}; color: {text};"
                             f" border: 1px solid {text}; }}")

    def pick_color(self, swatch: QPushButton, apply: Callable[[str], None]):
        '''Picks another color for swatch - applied ("#rrggbb") as it's picked, so it shows everywhere, and put back if cancelled.'''
        original = swatch.text()
        dialog = QColorDialog(QColor(original), self)

        def preview(color: QColor):
            apply(color.name())
            self.paint_swatch(swatch, color.name())
        dialog.currentColorChanged.connect(preview)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            preview(dialog.selectedColor())
        else:
            preview(QColor(original))


class MaterialEditorPopup(MaterialEditor, PopupWindow):
    '''
    Developers: every material of the current theme in a popup window over
    whatever page is open, so materials can be tuned against the real
    thing. Not modal - the app stays usable behind it. Edits show at once,
    everywhere; Save writes them to the theme's file. Only one is open at a
    time (see show_for).
    '''

    # What MaterialEditor's rows need from a SettingsPage (see SettingsSection)
    LABEL_WIDTH = 170
    CONTROL_WIDTH = 300
    SHOW_NOTES = False
    slider = SettingsPage.slider
    section = SettingsPage.section

    open_popup: ClassVar["MaterialEditorPopup | None"] = None

    @classmethod
    def show_for(cls, context: Context):
        '''Opens the popup - or brings the open one to the front.'''
        if cls.open_popup is None:
            cls.open_popup = cls(context)
            cls.open_popup.show()
        cls.open_popup.raise_()
        cls.open_popup.activateWindow()

    def __init__(self, context: Context):
        super().__init__(context.root, context, context.labels.get("material_editor_title"))
        self.labels = context.labels
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        # On closing, not once deleted (later) - so opening it again right away makes a new one
        self.finished.connect(lambda *_: setattr(MaterialEditorPopup, "open_popup", None))

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll.setStyleSheet("QScrollArea { background-color: transparent; border: none; }")
        self.body.addWidget(self.scroll, 1)
        self.build()

        self.save_button = self.add_button(self.labels.get("material_editor_save"), self.style.save_theme)
        self.save_button.setToolTip(self.labels.get("material_editor_tooltips_save"))
        self.add_button(self.labels.get("material_editor_close"), self.close)
        self.style.signals.edited.connect(self.refresh_save)
        self.refresh_save()

        # A theme change (another theme, mode or transparency) needs the rows
        # built again - on a timer, as the control that changed it is still in its signal
        self.rebuild_timer = QTimer(self)
        self.rebuild_timer.setSingleShot(True)
        self.rebuild_timer.setInterval(0)
        self.rebuild_timer.timeout.connect(self.rebuild)
        self.style.signals.changed.connect(self.rebuild_timer.start)

        # Most of the window's height - there are always more rows than fit, and they scroll
        self.resize(self.sizeHint().width(), context.root.height() * 4 // 5)

    def build(self):
        '''The rows, in a fresh body for the scroll area, sized so they never need a horizontal scrollbar.'''
        self.build_materials_tab()
        content = self.scroll.widget().sizeHint().width()
        self.scroll.setMinimumWidth(content + self.style.get_scrollbar_size())

    def rebuild(self):
        scrolled = self.scroll.verticalScrollBar().value()
        self.build()
        self.refresh_save()
        QTimer.singleShot(0, self.scroll, lambda: self.scroll.verticalScrollBar().setValue(scrolled))

    def refresh_save(self):
        style = self.style
        self.save_button.setEnabled(style.is_editable() and style.theme_family() in style.unsaved)

    def new_tab(self, name: str) -> QVBoxLayout:
        '''The scroll area's body, replacing the last one - there's one tab's worth of rows (see SettingsPage.new_tab).'''
        body = QWidget()
        self.style.set_material(body, "none")
        column = QVBoxLayout(body)
        column.setSpacing(self.style.igap)
        column.setContentsMargins(0, 0, self.style.igap, 0)
        column.addStretch(1)
        old = self.scroll.takeWidget()
        if old is not None:
            old.deleteLater()
        self.scroll.setWidget(body)
        return column
