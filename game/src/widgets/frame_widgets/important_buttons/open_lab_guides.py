from ._base_button import ImportantButton


class OpenLabGuides(ImportantButton):
    '''Opens the lab guides (see LabsModal) - at the lab for the workspace it's on, or at their title page.'''
    LABEL = "menu_bar_buttons_labs_button"
    TOOLTIP = "menu_bar_tooltips_labs_button"
    ICON = "book"
    OPENS = "modal"

    def on_click(self):
        from ...guide import LabsModal  # here - widgets imports important_buttons
        LabsModal.open(self.context)
