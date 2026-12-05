from ._base_button import ImportantButton


class ConnectToHomeNetwork(ImportantButton):
    '''
    Switches back to the home network - the same as the footer's Wi-Fi
    modal's button (see Footer.connect_home). Off, saying why in its
    tooltip, when there's no home network, it's on it already, or the
    Wi-Fi is switching.
    '''
    LABEL = "menu_bar_buttons_connect_home"
    TOOLTIP = "menu_bar_tooltips_connect_home"

    def __init__(self, context):
        super().__init__(context)
        reason = context.router.footer.home_unavailable_reason()
        self.setEnabled(reason is None)
        if reason is not None:
            self.setToolTip(reason)

    def on_click(self):
        self.context.router.footer.connect_home()
