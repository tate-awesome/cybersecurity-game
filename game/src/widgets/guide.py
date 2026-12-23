'''
The in-app guide: the design documents in assets/guide, read in a modal
that works like a small web browser (see GuideModal). The lab guides -
the lab handouts in assets/labs - are read the same way (see LabsModal).
A section's images are files beside it (see GuideBrowser).

Each chapter is a folder of sections, one markdown file each, listed in
file name order and titled by their first heading. guide.json names the
chapters (developer ones only show in developer mode) and the section
each page's "Help with this page" opens; labs.json just the chapters.
'''
import json
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import ClassVar

from PySide6.QtCore import Qt, QTimer, QUrl
from PySide6.QtGui import QColor, QDesktopServices, QFont, QFontMetrics, QImage, QPainter, QTextBlock, QTextDocument
from PySide6.QtWidgets import (QFrame, QGridLayout, QHBoxLayout, QLabel, QPushButton, QStackedWidget, QTextBrowser, QTreeWidget,
                               QTreeWidgetItem, QVBoxLayout, QWidget)

from ..app_core import Context
from ..app_core.context.style import NO_BACKGROUND
from .modal import ButtonModal, style_tables

# A place in the guide: (section path under assets/guide, which heading in it - 0 is its title)
Place = tuple[str, int]


@dataclass
class Section:
    path: str
    title: str
    markdown: str
    # Its subsections' (heading number, level, text), in order - the title, number 0, left out
    headings: list[tuple[int, int, str]] = field(default_factory=list)


@dataclass
class Chapter:
    title: str
    sections: list[Section]


def heading_blocks(document: QTextDocument) -> list[QTextBlock]:
    '''A markdown document's headings, in order.'''
    blocks, block = [], document.begin()
    while block.isValid():
        if block.blockFormat().headingLevel():
            blocks.append(block)
        block = block.next()
    return blocks


class GuideBook:
    '''Every chapter and section the player may read now, read from assets/guide - or another folder laid out like it, with its own index.'''

    def __init__(self, context: Context, root: Path | None = None, index_name: str = "guide.json"):
        self.chapters: list[Chapter] = []
        self.sections: dict[str, Section] = {}
        self.pages: dict[str, str] = {}
        self.intro: Place | None = None
        root = context.paths.guide if root is None else root
        self.root = root
        try:
            index = json.loads((root / index_name).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return
        developer = context.preferences.is_developer()
        for entry in index.get("chapters", []):
            if entry.get("developer") and not developer:
                continue
            folder = root / entry["folder"]
            sections = [self.read(f"{entry['folder']}/{path.name}", path.read_text(encoding="utf-8"))
                        for path in sorted(folder.glob("*.md"))]
            if sections:
                self.chapters.append(Chapter(entry.get("title", entry["folder"]), sections))
        self.sections = {section.path: section for chapter in self.chapters for section in chapter.sections}
        self.pages = index.get("pages", {})
        intro = index.get("intro")
        self.intro: Place | None = (intro, 0) if intro in self.sections else self.first()

    @staticmethod
    def read(path: str, markdown: str) -> Section:
        document = QTextDocument()
        document.setMarkdown(markdown)
        blocks = heading_blocks(document)
        title = blocks[0].text() if blocks else PurePosixPath(path).stem
        headings = [(number, block.blockFormat().headingLevel(), block.text()) for number, block in enumerate(blocks) if number]
        return Section(path, title, markdown, headings)

    def for_page(self, page: str | None) -> Place | None:
        '''The section about a page: its own entry in guide.json, or the longest prefix of it there - the first section if none.'''
        matches = [key for key in self.pages if key == page or (key.endswith("/") and (page or "").startswith(key))]
        for key in sorted(matches, key=len, reverse=True):
            if self.pages[key] in self.sections:
                return (self.pages[key], 0)
        return self.first()

    def first(self) -> Place | None:
        return (self.chapters[0].sections[0].path, 0) if self.chapters else None

    def has(self, place: Place | None) -> bool:
        return place is not None and place[0] in self.sections


class GuideBrowser(QTextBrowser):
    '''
    A text browser that finds a section's images beside its markdown
    (folder), and shows each at the size its DPI gives it, no wider than
    max_width. One drawn in grays on nothing - an equation - is redrawn in
    ink, the theme's text color: black ink wouldn't show on a dark theme.
    '''

    INCH = 0.0254  # meters
    SCREEN_DPI = 96

    def __init__(self, max_width: int):
        super().__init__()
        self.max_width = max_width
        self.folder = Path()
        self.ink = QColor()

    def loadResource(self, kind: int, name: QUrl):
        if kind != QTextDocument.ResourceType.ImageResource.value or name.scheme():
            return super().loadResource(kind, name)
        image = QImage(str(self.folder / name.path()))
        if image.isNull():
            return super().loadResource(kind, name)
        if image.hasAlphaChannel() and image.allGray():
            image = image.convertToFormat(QImage.Format.Format_ARGB32_Premultiplied)
            painter = QPainter(image)
            painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
            painter.fillRect(image.rect(), self.ink)
            painter.end()
        # Scaled here, smoothly, to the screen's own pixels - Qt's text layout scales roughly
        width = min(image.width() * self.SCREEN_DPI / (image.dotsPerMeterX() * self.INCH), self.max_width)
        ratio = self.devicePixelRatioF()
        image = image.scaledToWidth(max(1, round(width * ratio)), Qt.TransformationMode.SmoothTransformation)
        image.setDevicePixelRatio(ratio)
        return image


class GuideModal(ButtonModal):
    '''
    The guide, in a modal over the page: the sections along the left (each
    chapter's sections, and each section's subsections), the open section
    on the right, and Back, Forward and Help with this page along the top.

    Like a browser, it keeps its place and its history between openings -
    for as long as the app's open. Where the player went in it themselves
    (the list, a link, Back or Forward), it opens there again. Until they
    do - and again after Help with this page - it follows the page,
    opening at the section about whichever page it's opened on.
    '''

    WIDTH = 0.8
    HEIGHT = 0.8
    LIST_WIDTH = 0.28
    CELL_PADDING = 6
    # px of the open section's width an image can't have
    IMAGE_ROOM = 60
    # How solid the lines round table cells are, out of 255
    LINE_ALPHA = 70
    # px a heading may sit below the top and still count as the one being read
    HEADING_SLACK = 8
    # Its title, and what it says when its files are missing (labels keys)
    TITLE = "guide_title"
    MISSING = "guide_missing"
    # Whether it has Help with this page (and opens at the page's section until the player goes somewhere)
    FOLLOWS_PAGE = True

    place: ClassVar[Place | None] = None
    chosen: ClassVar[bool] = False
    back: ClassVar[list[Place]] = []
    forward: ClassVar[list[Place]] = []

    @classmethod
    def open(cls, context: Context, intro: bool = False) -> "GuideModal":
        '''
        Opens the guide where it was left or at this page's section (see
        the class) - or, intro, at the start of its tour of the app, as
        if the player had gone there themselves.
        '''
        modal = cls(context, intro)
        modal.show()
        return modal

    def __init__(self, context: Context, intro: bool = False):
        labels = context.labels
        super().__init__(context, labels.get(self.TITLE))
        style = context.style
        self.book = self.make_book(context)
        self.shown: str | None = None  # the section path in the browser
        self.scrolling = False  # while it scrolls itself (see scroll_to)
        self.items: dict[Place, QTreeWidgetItem] = {}

        root = context.root
        content = QWidget()
        content.setFixedSize(int(root.width() * self.WIDTH), int(root.height() * self.HEIGHT))
        column = QVBoxLayout(content)
        column.setContentsMargins(0, 0, 0, 0)
        column.setSpacing(style.igap)

        bar = QHBoxLayout()
        self.back_button = self.bar_button(labels.get("guide_back"), labels.get("guide_tooltips_back"), self.go_back)
        self.forward_button = self.bar_button(labels.get("guide_forward"), labels.get("guide_tooltips_forward"), self.go_forward)
        bar.addWidget(self.back_button)
        bar.addWidget(self.forward_button)
        bar.addStretch(1)
        if self.FOLLOWS_PAGE:
            bar.addWidget(self.bar_button(labels.get("guide_this_page"), labels.get("guide_tooltips_this_page"), self.this_page))
        column.addLayout(bar)

        split = QHBoxLayout()
        split.setSpacing(style.igap * 2)
        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.setFont(style.get_font())
        self.tree.setFixedWidth(int(content.width() * self.LIST_WIDTH))
        self.tree.itemClicked.connect(self.picked)
        split.addWidget(self.tree)

        # An image leaves room for the gap between, the scrollbar and the text's margins
        self.browser = GuideBrowser(int(content.width() * (1 - self.LIST_WIDTH)) - self.IMAGE_ROOM)
        self.browser.setOpenLinks(False)
        self.browser.anchorClicked.connect(self.follow)
        self.browser.setFont(style.get_font())
        self.browser.setFrameShape(QFrame.Shape.NoFrame)
        style.live_style(self.browser, lambda: f"QTextBrowser {{ background: transparent; border: none; color: {style.color('text')}; }}")
        self.browser.verticalScrollBar().valueChanged.connect(self.scrolled)
        split.addWidget(self.reader(), 1)
        column.addLayout(split, 1)
        self.body.addWidget(content)

        if not self.book.chapters:
            self.browser.setMarkdown(labels.get(self.MISSING))
            self.update_buttons()
            return
        self.fill_tree()
        cls = type(self)
        if intro and self.book.intro is not None:
            start = self.book.intro
            if cls.place is not None and cls.place != start:
                cls.back.append(cls.place)
                cls.forward.clear()
            cls.chosen = True
        else:
            start = self.start_place(context)
        # Shown once it's on screen and laid out at its size - scrolling to a heading needs that
        self.display(start)
        QTimer.singleShot(0, self, lambda: self.scroll_to(start[1]))

    def start_place(self, context: Context) -> Place:
        '''Where it opens (but for the intro): where the player left it, or else the section about this page.'''
        cls = type(self)
        page_place = self.book.for_page(context.router.current_page) if self.FOLLOWS_PAGE else self.book.first()
        start = cls.place if cls.chosen and self.book.has(cls.place) else page_place
        assert start is not None
        cls.chosen = cls.chosen and start == cls.place
        return start

    def make_book(self, context: Context) -> GuideBook:
        return GuideBook(context)

    def reader(self) -> QWidget:
        '''What sits right of the list: the browser.'''
        return self.browser

    def keybind_overrides(self):
        '''The Help keybind (F1 by default) closes it again, rather than opening another.'''
        return {"help": self.accept}

    def bar_button(self, text: str, tooltip: str, clicked) -> QPushButton:
        button = QPushButton(text)
        button.setFont(self.style.get_font())
        button.setToolTip(tooltip)
        button.clicked.connect(clicked)
        return button

    # The list along the left
    def fill_tree(self):
        bold = QFont(self.style.get_font())
        bold.setBold(True)
        for chapter in self.book.chapters:
            chapter_item = QTreeWidgetItem(self.tree, [chapter.title])
            chapter_item.setFont(0, bold)
            chapter_item.setData(0, Qt.ItemDataRole.UserRole, (chapter.sections[0].path, 0))
            for section in chapter.sections:
                section_item = QTreeWidgetItem(chapter_item, [section.title])
                self.remember_item(section_item, (section.path, 0))
                # Each subsection under the one before it of a higher level - or the section
                parents: list[tuple[int, QTreeWidgetItem]] = []
                for number, level, text in section.headings:
                    while parents and parents[-1][0] >= level:
                        parents.pop()
                    item = QTreeWidgetItem(parents[-1][1] if parents else section_item, [text])
                    self.remember_item(item, (section.path, number))
                    parents.append((level, item))
            chapter_item.setExpanded(True)

    def remember_item(self, item: QTreeWidgetItem, place: Place):
        item.setData(0, Qt.ItemDataRole.UserRole, place)
        self.items[place] = item

    def mark(self, place: Place):
        '''Selects place's item in the list - its section's the only one open - without going there again.'''
        item = self.items.get(place)
        if item is None:
            return
        section = self.items.get((place[0], 0))
        for other in self.items.values():
            if other.parent() is not None and other.parent().parent() is None and other is not section:
                other.setExpanded(False)
        parent = item.parent()
        while parent is not None:
            parent.setExpanded(True)
            parent = parent.parent()
        self.tree.blockSignals(True)
        self.tree.setCurrentItem(item)
        self.tree.blockSignals(False)
        self.tree.scrollToItem(item)

    def picked(self, item: QTreeWidgetItem):
        place = item.data(0, Qt.ItemDataRole.UserRole)
        if place is not None:
            self.go(tuple(place), chosen=True)

    # Going places
    def go(self, place: Place, chosen: bool):
        '''Shows place, remembering where it was in the history.'''
        cls = type(self)
        if cls.place is not None and cls.place != place:
            cls.back.append(cls.place)
            cls.forward.clear()
        cls.chosen = chosen
        self.show_place(place)

    def go_back(self):
        self.step(type(self).back, type(self).forward)

    def go_forward(self):
        self.step(type(self).forward, type(self).back)

    def step(self, source: list[Place], other: list[Place]):
        '''Back or Forward: the latest place in source still in the guide (one only developers see may not be).'''
        cls = type(self)
        while source:
            place = source.pop()
            if self.book.has(place):
                if cls.place is not None:
                    other.append(cls.place)
                cls.chosen = True
                self.show_place(place)
                return
        self.update_buttons()

    def this_page(self):
        place = self.book.for_page(self.context.router.current_page)
        if place is not None:
            self.go(place, chosen=False)

    def follow(self, url: QUrl):
        '''A link: the web in the browser, another section - relative to this one - here.'''
        if url.scheme() in ("http", "https", "mailto"):
            QDesktopServices.openUrl(url)
            return
        if self.shown is None:
            return
        path = str(PurePosixPath(self.shown).parent / url.path())
        parts: list[str] = []
        for part in path.split("/"):
            if part == "..":
                parts = parts[:-1]
            elif part not in ("", "."):
                parts.append(part)
        target = "/".join(parts)
        if target in self.book.sections:
            self.go((target, 0), chosen=True)

    def show_place(self, place: Place):
        self.display(place)
        self.scroll_to(place[1])

    def display(self, place: Place):
        '''Puts place's section in the browser, if it isn't already, and marks it.'''
        type(self).place = place
        if place[0] != self.shown:
            self.shown = place[0]
            self.scrolling = True
            self.browser.folder = (self.book.root / place[0]).parent
            self.browser.ink = QColor(self.style.color("text"))
            self.browser.setMarkdown(self.book.sections[place[0]].markdown)
            # Lines round the cells: the text color, mostly see-through (like the footer's between items)
            lines = QColor(self.style.color("text"))
            lines.setAlpha(self.LINE_ALPHA)
            style_tables(self.browser.document(), self.CELL_PADDING, lines=lines)
            self.scrolling = False
        self.mark(place)
        self.update_buttons()

    def scroll_to(self, number: int):
        '''Scrolls the section's heading number to the top - as near as the scrollbar goes.'''
        blocks = heading_blocks(self.browser.document())
        top = 0
        if 0 < number < len(blocks):
            top = int(self.browser.document().documentLayout().blockBoundingRect(blocks[number]).top())
        self.scrolling = True
        # Qt only gets round to the scrollbar's range later - until then it'd stop short, more so with images below
        bar = self.browser.verticalScrollBar()
        bar.setMaximum(max(0, int(self.browser.document().size().height()) - self.browser.viewport().height()))
        bar.setValue(top)
        self.scrolling = False

    def scrolled(self, value: int):
        '''The player scrolling: the subsection at the top is where they are now - marked, and kept for next time.'''
        if self.scrolling or self.shown is None:
            return
        layout = self.browser.document().documentLayout()
        number = 0
        for index, block in enumerate(heading_blocks(self.browser.document())):
            if layout.blockBoundingRect(block).top() <= value + self.HEADING_SLACK:
                number = index
        place = (self.shown, number)
        if place != type(self).place:
            type(self).place = place
            self.mark(place)

    def update_buttons(self):
        self.back_button.setEnabled(any(self.book.has(place) for place in type(self).back))
        self.forward_button.setEnabled(any(self.book.has(place) for place in type(self).forward))


# The lab guides' title page, as a place in them - before every lab
LABS_TITLE: Place = ("", 0)


class LabsBook(GuideBook):
    '''
    The lab guides, read from assets/labs: like the guide's, but with a
    title page (LABS_TITLE) before the first lab. labs.json's "pages" names
    the lab each lesson workspace is for; any other page has the title.
    '''

    def __init__(self, context: Context):
        super().__init__(context, context.paths.labs, "labs.json")

    def first(self) -> Place:
        return LABS_TITLE

    def has(self, place: Place | None) -> bool:
        return place == LABS_TITLE or super().has(place)


class LabsTitle(QWidget):
    '''
    The lab guides' title page: the title menu's look - its title over the
    background visual (the user's pick, as on the title page), and a
    button for each chapter, opening its first lab.
    '''

    # As the title menu: its left margin, a fraction of the width, and that margin's floor in px
    LEFT_MARGIN = 0.08
    MIN_LEFT_MARGIN = 40
    # The most of the width (past the margins) the title can take - it shrinks from the title font's size to fit
    TITLE_ROOM = 0.92

    def __init__(self, context: Context, chapters: list[tuple[str, Callable[[], None]]]):
        super().__init__()
        from .visuals import VisualBackground
        from .frame_widgets.important_buttons import PAGE_MARK
        style = context.style
        self.style = style
        background = VisualBackground(self, context, None if style.background_visual == NO_BACKGROUND else style.background_visual,
                                      in_layout=False)
        background.follow_preferences(menu=True)

        self.grid = QGridLayout(self)
        self.title = QLabel(context.labels.get("labs_title_page"))
        self.title.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignBottom)
        self.grid.addWidget(self.title, 1, 1)
        self.grid.setRowMinimumHeight(1, style.gap2[1])
        row = 2
        for text, clicked in chapters:
            button = QPushButton(f"{text} {PAGE_MARK}")
            button.setFont(style.get_font("title_btn"))
            style.mark_menu_button(button)
            button.clicked.connect(clicked)
            self.grid.addWidget(button, row, 1, Qt.AlignmentFlag.AlignLeft)
            row += 1
        self.grid.setRowStretch(0, 1)
        self.grid.setRowStretch(row, 1)
        self.grid.setColumnStretch(2, 1)

    def resizeEvent(self, event):
        margin = max(self.MIN_LEFT_MARGIN, round(self.width() * self.LEFT_MARGIN))
        self.grid.setColumnMinimumWidth(0, margin)
        # The title font, as big as fits on one line
        font = QFont(self.style.get_font("title"))
        room = (self.width() - 2 * margin) * self.TITLE_ROOM
        width = QFontMetrics(font).horizontalAdvance(self.title.text())
        if width > room > 0:
            font.setPointSizeF(max(8.0, font.pointSizeF() * room / width))
        self.title.setFont(font)
        super().resizeEvent(event)


class LabsModal(GuideModal):
    '''
    The lab guides - the handout for each Attacker and Defender lab, from
    assets/labs - read like the guide: the labs along the left, the open
    one on the right, Back and Forward along the top, and a title page
    before the first lab (see LabsTitle).

    It opens at the lab for the workspace it's opened on (labs.json's
    "pages") - where the player left it in that lab, if they were last
    reading it - and on any other page at its title page. Keeps its own
    place and history, apart from the guide's.
    '''

    TITLE = "labs_title"
    MISSING = "labs_missing"
    FOLLOWS_PAGE = False

    place: ClassVar[Place | None] = None
    chosen: ClassVar[bool] = False
    back: ClassVar[list[Place]] = []
    forward: ClassVar[list[Place]] = []

    def make_book(self, context: Context) -> GuideBook:
        return LabsBook(context)

    def reader(self) -> QWidget:
        '''The browser, with the title page in front of it while that's open.'''
        self.stack = QStackedWidget()
        self.stack.addWidget(self.browser)
        chapters = [(chapter.title, lambda path=chapter.sections[0].path: self.go((path, 0), chosen=True))
                    for chapter in self.book.chapters]
        self.title_page = LabsTitle(self.context, chapters)
        self.stack.addWidget(self.title_page)
        return self.stack

    def start_place(self, context: Context) -> Place:
        '''This workspace's lab (where the player was in it, if they were last reading it), or else the title page.'''
        cls = type(self)
        start = self.book.for_page(context.router.current_page)
        assert start is not None
        if cls.place is not None and cls.place[0] == start[0] and self.book.has(cls.place):
            start = cls.place
        # Back returns to where it was left
        if cls.place is not None and cls.place != start and self.book.has(cls.place):
            cls.back.append(cls.place)
            cls.forward.clear()
        return start

    def fill_tree(self):
        '''The title page first, then the labs.'''
        title = QTreeWidgetItem(self.tree, [self.context.labels.get("labs_title_page")])
        title.setFont(0, self.tree.font())
        self.remember_item(title, LABS_TITLE)
        super().fill_tree()

    def display(self, place: Place):
        if place == LABS_TITLE:
            type(self).place = place
            self.stack.setCurrentWidget(self.title_page)
            self.mark(place)
            self.update_buttons()
            return
        self.stack.setCurrentWidget(self.browser)
        super().display(place)

    def keybind_overrides(self):
        '''The Help keybind opens the guide over it as usual.'''
        return {}
