from ...modal import message
from ._base_button import ImportantButton


class ShowHelpMessage(ImportantButton):
    '''Shows a help modal for the current page.'''
    LABEL = "menu_bar_buttons_help_button"
    TOOLTIP = "menu_bar_tooltips_help_button"
    ICON = "info-circle"
    OPENS = "modal"

    def on_click(self):
        self.show_help(self.context, self.window())

    @classmethod
    def show_help(cls, context, parent):
        '''The help modal over parent - also the Help keybind's (F1 by default, see KeyBinds).'''
        message(parent, context, cls.help_message(context))

    @staticmethod
    def help_message(context) -> str:
        # TODO get help from progress and current page
        return "You need to do something"
