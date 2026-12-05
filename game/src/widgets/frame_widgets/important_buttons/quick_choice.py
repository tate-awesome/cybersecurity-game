from PySide6.QtCore import Qt
from PySide6.QtWidgets import QComboBox, QHBoxLayout, QLabel, QWidget
from ....app_core import Context


class QuickChoice(QWidget):
    '''
    A labeled combo box that can sit in a ButtonGroup's sections beside its
    buttons (see MenuBar.RIGHT_ZONE_GROUPS) - for a pick from a list, which
    a button opening an overlay of its own would make a second popup of.
    Its list is a ChoiceList like every combo box's, so it only opens on a
    click, never on the mouse passing over it.

    Subclasses set LABEL/TOOLTIP (labels keys) and give choices, current and
    pick. Picking one leaves the group's overlay open - through a page
    rebuild too (see Router.refresh).
    '''
    LABEL = "menu_bar_buttons__default"
    TOOLTIP: str | None = None

    def __init__(self, context: Context):
        super().__init__()
        self.context = context
        style, labels = context.style, context.labels
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(style.igap)
        label = QLabel(labels.get(self.LABEL))
        label.setFont(style.get_font())
        layout.addWidget(label)
        # Widened to its neighbors' by its ButtonGroup, so their combo boxes line up (see align_labels)
        self.label = label

        choices = self.choices()
        current = self.current()
        # A current value that isn't one of the choices (e.g. a preset the
        # preferences still name) - shown as such, so any pick switches back
        if current not in choices:
            choices = {**choices, current: self.unlisted_text(current)}
        self.values = list(choices)
        self.combo = QComboBox()
        self.combo.setFont(style.get_font())
        self.combo.addItems(list(choices.values()))
        for index, value in enumerate(self.values):
            tip = self.tip(value)
            if tip:
                self.combo.setItemData(index, tip, Qt.ItemDataRole.ToolTipRole)
        self.combo.setCurrentIndex(self.values.index(current))
        self.combo.currentIndexChanged.connect(lambda index: self.pick(self.values[index]))
        layout.addWidget(self.combo, 1)
        if self.TOOLTIP is not None:
            tooltip = labels.get(self.TOOLTIP)
            label.setToolTip(tooltip)
            self.combo.setToolTip(tooltip)

    @classmethod
    def is_available(cls, context: Context) -> bool:
        '''Whether this choice makes sense right now - placements skip it if not.'''
        return True

    def choices(self) -> dict[str, str]:
        '''Stored value -> shown text, in order.'''
        return {}

    def current(self) -> str:
        return ""

    def unlisted_text(self, value: str) -> str:
        '''What a current value that isn't among the choices is shown as.'''
        return str(value)

    def tip(self, value: str) -> str | None:
        '''A choice's own tooltip, in its list.'''
        return None

    def pick(self, value: str):
        pass


def align_labels(choices: list[QuickChoice]):
    '''Gives each choice's label the widest one's width, so their combo boxes start at the same left edge.'''
    width = max((choice.label.sizeHint().width() for choice in choices), default=0)
    for choice in choices:
        choice.label.setFixedWidth(width)
