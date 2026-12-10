from PySide6.QtCore import Qt
from PySide6.QtWidgets import QAbstractItemView, QHeaderView, QTreeWidget, QTreeWidgetItem, QWidget

from ....app_core import Context


class PacketTreeview:
    """
    Wraps a QTreeWidget into a small row-oriented API, so callers never need
    to import or touch QTreeWidget directly. QTreeWidget already provides
    its own scrollbars and (via the app-wide stylesheet built in Style) its
    own theming, so this needs none of the manual ttk.Style/scrollbar wiring
    the tkinter version did.
    """

    def __init__(self, parent: QWidget, context: Context):
        self.context = context
        self.style = context.style
        self.columns = list(context.labels.group("packet_columns").keys())

        self._items: dict[str, QTreeWidgetItem] = {}
        self.frame = self._tree = self._build(parent)

    # ------------------------------------------------------------------
    # Construction / styling
    # ------------------------------------------------------------------
    def _build(self, parent: QWidget) -> QTreeWidget:
        tree = QTreeWidget()
        tree.setFont(self.style.get_font("treeview"))
        tree.setStyleSheet("QTreeWidget::item { padding: 4px; }")
        tree.setAlternatingRowColors(True)

        tree.setColumnCount(len(self.columns))
        tree.setHeaderLabels([self.context.labels.get(f"packet_columns_{col}") for col in self.columns])
        tree.setRootIsDecorated(False)  # flat table, no expand arrows - matches show="headings"
        tree.setUniformRowHeights(True)
        # By pixel, not row, so the wheel can glide it (see SmoothWheel)
        tree.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        tree.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        tree.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        header = tree.header()
        header.setMinimumSectionSize(50)
        for i, col in enumerate(self.columns):
            tree.setColumnWidth(i, int(self.style.get_column_width(col)))
            if col == "Info":
                header.setSectionResizeMode(i, QHeaderView.ResizeMode.Stretch)

        # Stretch 1: see Scrollable.__init__ for why (same Panel-body/
        # trailing-filler interaction).
        parent.layout().addWidget(tree, 1)
        return tree

    # ------------------------------------------------------------------
    # Selection
    # ------------------------------------------------------------------
    def bind_select(self, callback):
        self._tree.itemSelectionChanged.connect(callback)

    def selection(self):
        return [item.data(0, Qt.ItemDataRole.UserRole) for item in self._tree.selectedItems()]

    def select(self, row_id):
        item = self._items.get(row_id)
        if item is not None:
            self._tree.setCurrentItem(item)
            self._tree.scrollToItem(item)

    def select_last(self):
        count = self._tree.topLevelItemCount()
        if count:
            self.select(self._tree.topLevelItem(count - 1).data(0, Qt.ItemDataRole.UserRole))

    # ------------------------------------------------------------------
    # Columns
    # ------------------------------------------------------------------
    def set_visible_columns(self, columns):
        '''Shows just these columns, left to right in this order - the rest are hidden after them.'''
        visible = set(columns)
        header = self._tree.header()
        for position, col in enumerate(columns):
            if col in self.columns:
                header.moveSection(header.visualIndex(self.columns.index(col)), position)
        for i, col in enumerate(self.columns):
            self._tree.setColumnHidden(i, col not in visible)

    # ------------------------------------------------------------------
    # Row CRUD
    # ------------------------------------------------------------------
    def get_ids(self):
        return [self._tree.topLevelItem(i).data(0, Qt.ItemDataRole.UserRole) for i in range(self._tree.topLevelItemCount())]

    def get(self, row_id):
        item = self._items[row_id]
        return [item.text(i) for i in range(len(self.columns))]

    def create(self, row_id, values, index="end"):
        item = QTreeWidgetItem([str(v) for v in values])
        item.setData(0, Qt.ItemDataRole.UserRole, row_id)
        if index == "end":
            self._tree.addTopLevelItem(item)
        else:
            self._tree.insertTopLevelItem(index, item)
        self._items[row_id] = item

    def append_rows(self, rows):
        """
        Appends (row_id, values) rows at the bottom in one batch. The buffer
        hands packets over oldest first, numbered past the last read, so
        they're already in order - no sorted insert needed.
        """
        items = []
        for row_id, values in rows:
            item = QTreeWidgetItem([str(v) for v in values])
            item.setData(0, Qt.ItemDataRole.UserRole, row_id)
            self._items[row_id] = item
            items.append(item)
        self._tree.addTopLevelItems(items)

    def edit(self, row_id, values):
        item = self._items[row_id]
        for i, value in enumerate(values):
            item.setText(i, str(value))

    def delete(self, row_id):
        item = self._items.pop(row_id, None)
        if item is not None:
            index = self._tree.indexOfTopLevelItem(item)
            self._tree.takeTopLevelItem(index)

    def clear(self):
        self._tree.clear()
        self._items.clear()

    def count(self):
        return self._tree.topLevelItemCount()

    def trim_oldest(self, overflow_count):
        for _ in range(overflow_count):
            item = self._tree.takeTopLevelItem(0)
            self._items.pop(item.data(0, Qt.ItemDataRole.UserRole), None)

    # ------------------------------------------------------------------
    # Scrolling
    # ------------------------------------------------------------------
    def set_updates_enabled(self, enabled: bool):
        self._tree.setUpdatesEnabled(enabled)

    def scroll_to_bottom(self):
        self._tree.scrollToBottom()
