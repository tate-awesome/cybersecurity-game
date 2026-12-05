from ...visuals import background_choices
from .quick_choice import QuickChoice


class SelectBackground(QuickChoice):
    '''
    The background selector, like the theme selector (see
    SelectColorTheme): No Background, then each visual (see
    visuals.background_choices) in a combo box - picking one plays it
    behind every page. Quick Settings stays open, to try another.
    '''
    LABEL = "menu_bar_buttons_select_background_button"
    TOOLTIP = "menu_bar_tooltips_select_background_button"

    def choices(self) -> dict[str, str]:
        return background_choices(self.context)

    def current(self) -> str:
        return self.context.style.background_visual

    def tip(self, value: str) -> str | None:
        return self.context.labels.get(f"visual_descriptions_{value}")

    def pick(self, value: str):
        self.context.style.set_background(visual=value)
