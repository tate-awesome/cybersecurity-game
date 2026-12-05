from ...modal import confirm_dialog
from ._base_button import ImportantButton
from .reset_saved_workspace_layout import ResetSavedWorkspaceLayout


class RefreshCurrentPage(ImportantButton):
    '''
    Asks first, then autosaves the current page and rebuilds it - a
    workspace with its layout reset too: its panels back where they
    started, at their default sizes (see ResetSavedWorkspaceLayout).
    '''
    LABEL = "menu_bar_buttons_refresh_button"
    TOOLTIP = "menu_bar_tooltips_refresh_button"
    ICON = "reload"
    OPENS = "warning"  # it asks first
    MESSAGE = "Refresh this page?\nIt's rebuilt, keeping your inputs and everything running."
    WORKSPACE_MESSAGE = ("Refresh this workspace?\nIt's rebuilt with its panels back where they started, at their default sizes. "
                         "Your inputs and everything running are kept.")

    def on_click(self):
        self.ask(self.context, self.window())

    @classmethod
    def ask(cls, context, parent):
        '''The confirm dialog over parent, then the refresh. (The Refresh keybind skips both, see KeyBinds.)'''
        if ResetSavedWorkspaceLayout.is_available(context):
            confirm_dialog(parent, context, cls.WORKSPACE_MESSAGE, "Yes, refresh", "No, cancel",
                           lambda: cls.reset_layout(context))
        else:
            confirm_dialog(parent, context, cls.MESSAGE, "Yes, refresh", "No, cancel", context.router.refresh)

    @staticmethod
    def reset_layout(context):
        key = context.router.current_page
        context.save_page()
        context.pages.delete_saved_page_part(key, ResetSavedWorkspaceLayout.PART)
        context.router.refresh(save=False)
