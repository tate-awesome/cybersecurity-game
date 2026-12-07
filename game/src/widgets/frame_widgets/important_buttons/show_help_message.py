from ._base_button import ImportantButton


class ShowHelpMessage(ImportantButton):
    '''Opens the guide (see GuideModal) - where the player left it, or at the part about this page.'''
    LABEL = "menu_bar_buttons_help_button"
    TOOLTIP = "menu_bar_tooltips_help_button"
    ICON = "info-circle"
    OPENS = "modal"

    def on_click(self):
        self.show_help(self.context, self.window())

    @classmethod
    def show_help(cls, context, parent):
        '''The guide over the window - also the Help keybind's (F1 by default, see KeyBinds).'''
        from ...guide import GuideModal  # here - widgets imports important_buttons
        GuideModal.open(context)


class OpenGuideIntro(ImportantButton):
    '''
    The title menu's Help: the guide at its tour of the app (guide.json's
    "intro"), not at the title page's own section like the Help button.
    '''
    LABEL = "menu_bar_buttons_help_button"
    TOOLTIP = "menu_bar_tooltips_guide_intro_button"
    ICON = "info-circle"
    OPENS = "modal"

    def on_click(self):
        from ...guide import GuideModal
        GuideModal.open(self.context, intro=True)
