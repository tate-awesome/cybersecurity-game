from ._base_button import ImportantButton


class _ZoomButton(ImportantButton):
    '''
    One step of the zoom, as its keybind does (see KeyBinds) - off where
    it would do nothing: Zoom In at the largest step, Zoom Out at the
    smallest, Reset at 100% already. A zoom rebuilds the page.
    '''

    def __init__(self, context):
        super().__init__(context)
        self.setEnabled(self.can_change())

    def scale_index(self) -> int:
        style = self.context.style
        return style.ui_scales.index(int(style.ui_scale))

    def can_change(self) -> bool:
        return True


class ZoomIn(_ZoomButton):
    LABEL = "menu_bar_buttons_zoom_in"
    TOOLTIP = "menu_bar_tooltips_zoom_in"

    def can_change(self) -> bool:
        return self.scale_index() < len(self.context.style.ui_scales) - 1

    def on_click(self):
        self.context.keybinds.zoom_in()


class ZoomOut(_ZoomButton):
    LABEL = "menu_bar_buttons_zoom_out"
    TOOLTIP = "menu_bar_tooltips_zoom_out"

    def can_change(self) -> bool:
        return self.scale_index() > 0

    def on_click(self):
        self.context.keybinds.zoom_out()


class ResetZoom(_ZoomButton):
    '''Back to 100% - labeled with the zoom now, so it shows it too.'''
    LABEL = "menu_bar_buttons_zoom_reset"
    TOOLTIP = "menu_bar_tooltips_zoom_reset"

    def __init__(self, context):
        super().__init__(context)
        self.setText(f"{context.style.ui_scale:.0f}%")

    def can_change(self) -> bool:
        return int(self.context.style.ui_scale) != 100

    def on_click(self):
        self.context.keybinds.zoom_reset()
