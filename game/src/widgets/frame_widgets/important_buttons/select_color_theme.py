from .quick_choice import QuickChoice


class SelectColorTheme(QuickChoice):
    '''
    The theme selector: the default themes (see style.CURATED_THEMES) in a
    combo box - picking one applies it in the current mode.
    '''
    LABEL = "menu_bar_buttons_theme_button"
    TOOLTIP = "menu_bar_tooltips_theme_button"

    def choices(self) -> dict[str, str]:
        return self.context.style.theme_choices()

    def current(self) -> str:
        return self.context.style.theme_family()

    def unlisted_text(self, value: str) -> str:
        return self.context.labels.get("settings_page_custom_theme")

    def tip(self, value: str) -> str | None:
        return self.context.style.preset_info.get(value, {}).get("note")

    def pick(self, value: str):
        if value not in self.context.style.theme_choices():
            return  # the custom theme it was on - nothing to switch to
        # Rebuilds the page (see Style.set_theme) - the overlays open now come back open (see Router.refresh)
        self.context.style.set_family(value)
