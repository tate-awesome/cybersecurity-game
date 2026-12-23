'''
PULLS THE IMAGES OUT OF THE LAB DOCUMENTS AND INTO game/assets/labs

    python lab_images.py <the Drive folder's zip, or a folder of .docx files>

In Google Drive, right-click the labs folder and pick Download: Drive
hands back a zip with every lab as a .docx, which keeps each image and
the exact spot it sits in. A document is matched to its lab by its title
("Defender Lab 6: ..." is defender/06_*.md). For each image, this:
    - saves it to assets/labs/<chapter>/images, with the size it has in
      the document written into the PNG (its DPI) - the lab guides show
      it at that size (see widgets/guide.py's GuideBrowser). Equations
      are shown larger (see EQUATION_WIDTH)
    - links it in the lab's markdown, after the same paragraph it
      follows in the document. An image already linked is left where it is
    - lists it in assets/labs/images.json: the lab, the heading and text
      it sits between, and its sizes
Nothing but the standard library is needed. Safe to run again.
'''
import hashlib, io, json, re, struct, sys, zipfile, zlib
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath

LABS = Path(__file__).resolve().parent / "assets" / "labs"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
WP = "{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}"
EMU_PER_PX = 9525  # the document's length unit, at 96 pixels an inch
# The width equations are shown at, instead of the document's (px): there they're small, and each
# a different size. They're drawn on equally wide images, so one width gives them all one text size
EQUATION_WIDTH = 760
EQUATIONS = {("defender", 6)}  # the labs whose images are equations
PNG = b"\x89PNG\r\n\x1a\n"

# The documents don't describe their images, so each one's file name and alt
# text is here, by lab and order in it. One not listed is just numbered.
NAMES = {
    ("defender", 1): [("hvac_model", "HVAC model: the client sends the actual room temperature to the server, which sends back a heater command")],
    ("defender", 2): [("submarine_model", "Submarine model: the client sends X, Y and heading angle to the server, which sends back speed and rudder angle")],
    ("defender", 6): [
        ("predicted_state", "Predicted state: x̂ₖ⁻ = f(x̂ₖ₋₁, uₖ)"),
        ("state_transition_jacobian", "State Transition Jacobian: Fₖ = ∂f/∂x at x̂ₖ₋₁"),
        ("predicted_covariance", "Predicted covariance: Pₖ⁻ = Fₖ Pₖ₋₁ Fₖᵀ + Qₖ"),
        ("measurement_residual", "Measurement residual: yₖ = zₖ − h(x̂ₖ⁻)"),
        ("measurement_jacobian", "Measurement Jacobian: Hₖ = ∂h/∂x at x̂ₖ⁻"),
        ("kalman_gain", "Kalman Gain: Kₖ = Pₖ⁻ Hₖᵀ (Hₖ Pₖ⁻ Hₖᵀ + Rₖ)⁻¹"),
        ("updated_state", "Updated state estimate: x̂ₖ = x̂ₖ⁻ + Kₖ yₖ"),
        ("updated_covariance", "Updated covariance: Pₖ = (I − Kₖ Hₖ) Pₖ⁻")],
    ("defender", 7): [
        ("modbus_channel", "MODBUS channel: the room sends temperature to the server, which sends back damper status"),
        ("http_channel", "HTTP channel: temperature and damper status pass between the room and the server through the access point")],
    ("defender", 8): [
        ("modbus_channel", "MODBUS channel: the submarine sends X, Y and heading to the server, which sends back velocity and rudder angle"),
        ("http_channel", "HTTP channel: position, heading, velocity and rudder angle pass between the submarine and the server through the access point")],
}
# The lines standing in for images in the markdown: this one, for a single image...
STAND_IN = re.compile(r"^\*The (graphic|model diagram) is an image in the original lab document.*\*$")
# ...and this one, for a whole section's
STAND_IN_ALL = re.compile(r"^\*The original lab document shows each step above as an equation image.*\*$")


def documents(source: Path):
    '''Every .docx in a zip or a folder: (file name, its bytes).'''
    if source.is_dir():
        for path in sorted(source.rglob("*.docx")):
            yield path.name, path.read_bytes()
    else:
        with zipfile.ZipFile(source) as archive:
            for name in sorted(archive.namelist()):
                if name.endswith(".docx"):
                    yield PurePosixPath(name).name, archive.read(name)


def text_of(block: ET.Element) -> str:
    return "".join(t.text or "" for t in block.iter(f"{W}t")).strip()


def key(text: str) -> str:
    '''Text to compare by: letters and digits alone, so list numbers, markdown and curly quotes don't matter.'''
    text = re.sub(r"^\s*(#+|\d+\.|[-*])\s+", "", text)
    return re.sub(r"[\W_]+", "", text).lower()


def images_in(document: bytes):
    '''A document's images, in order: its bytes, the size it's shown at (px), and the text before and after it.'''
    with zipfile.ZipFile(io.BytesIO(document)) as archive:
        targets = {r.get("Id"): r.get("Target") for r in ET.fromstring(archive.read("word/_rels/document.xml.rels"))}
        body = ET.fromstring(archive.read("word/document.xml")).find(f"{W}body")
        assert body is not None
        blocks = list(body)
        texts = [text_of(block) for block in blocks]
        for index, block in enumerate(blocks):
            for drawing in block.iter(f"{W}drawing"):
                blip, extent = drawing.find(f".//{A}blip"), drawing.find(f".//{WP}extent")
                if blip is None or extent is None:
                    print("  ! a drawing with no picture in it (a chart or shape) - skipped")
                    continue
                crop = drawing.find(f".//{A}srcRect")
                if crop is not None and any(int(side) for side in crop.attrib.values()):
                    print("  ! an image is cropped in the document - the whole image is saved")
                shown = tuple(round(int(extent.get(side, "0")) / EMU_PER_PX) for side in ("cx", "cy"))
                before = texts[index] or next((t for t in reversed(texts[:index]) if t), "")
                after = next((t for t in texts[index + 1:] if t), "")
                yield archive.read("word/" + targets[blip.get(f"{R}embed")]), shown, before, after


def with_dpi(png: bytes, shown_width: int) -> tuple[bytes, int, int]:
    '''The PNG with the DPI that makes it shown_width px wide on a 96 DPI screen, and its own width and height.'''
    width, height = struct.unpack(">II", png[16:24])
    per_meter = round(width / shown_width * 96 / 0.0254)
    data = b"pHYs" + struct.pack(">IIB", per_meter, per_meter, 1)
    chunk = struct.pack(">I", 9) + data + struct.pack(">I", zlib.crc32(data))
    out, at = [png[:33], chunk], 33  # after the signature and header
    while at < len(png):
        size = struct.unpack(">I", png[at:at + 4])[0] + 12
        if png[at + 4:at + 8] != b"pHYs":
            out.append(png[at:at + size])
        at += size
    return b"".join(out), width, height


def place(lines: list[str], link: str, before: str, after: str) -> bool:
    '''Links an image after the line that before is, in place of a stand-in there. False if that line isn't there.'''
    found = [n for n, line in enumerate(lines) if line.strip() and key(line) == key(before)]
    if len(found) != 1:
        return False
    at = found[0] + 1
    following = next((n for n in range(at, len(lines)) if lines[n].strip()), None)
    if following is not None and STAND_IN.match(lines[following]):
        lines[following] = link
    else:
        # The document's "OR" between an equation and it in words, dropped from the markdown with the equation
        lines[at:at] = ["", link] + (["", "OR"] if after == "OR" else [])
    return True


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    listed, problems = [], 0
    for name, document in documents(Path(sys.argv[1])):
        title = re.match(r"(Attacker|Defender) Lab (\d+)", name)
        if title is None:
            print(f"{name}: not a lab - skipped")
            continue
        chapter, number = title[1].lower(), int(title[2])
        markdown = next((LABS / chapter).glob(f"{number:02}_*.md"), None)
        if markdown is None:
            print(f"{name}: no {chapter}/{number:02}_*.md - skipped")
            problems += 1
            continue
        images = list(images_in(document))
        print(f"{chapter}/{markdown.name}: {len(images)} image(s)")
        if not images:
            continue
        lines = markdown.read_text(encoding="utf-8").split("\n")
        names = NAMES.get((chapter, number), [])
        entries, unplaced = [], 0
        for order, (data, shown, before, after) in enumerate(images, 1):
            slug, alt = names[order - 1] if order <= len(names) else ("image", f"Image {order}")
            if not data.startswith(PNG):
                print(f"  ! image {order} isn't a PNG - convert it by hand")
                problems += 1
                continue
            show_width = EQUATION_WIDTH if (chapter, number) in EQUATIONS else shown[0]
            data, width, height = with_dpi(data, show_width)
            file = f"{number:02}_{order}_{slug}.png"
            (LABS / chapter / "images").mkdir(exist_ok=True)
            (LABS / chapter / "images" / file).write_bytes(data)
            link = f"![{alt}](images/{file})"
            if not any(f"(images/{file})" in line for line in lines) and not place(lines, link, before, after):
                print(f"  ! image {order} ({file}) saved, but not linked: its paragraph isn't in the markdown: {before[:70]!r}")
                unplaced += 1
            entries.append({"file": f"{chapter}/images/{file}", "lab": lines[0].lstrip("# "), "section": f"{chapter}/{markdown.name}",
                            "order": order, "alt": alt, "after_text": before, "before_text": after,
                            "document_px": list(shown), "shown_px": [show_width, round(show_width * height / width)],
                            "image_px": [width, height], "sha256": hashlib.sha256(data).hexdigest()})
        if not unplaced:
            for n in [n for n, line in enumerate(lines) if STAND_IN_ALL.match(line)]:
                del lines[n:n + 2]
        problems += unplaced
        markdown.write_text("\n".join(lines), encoding="utf-8", newline="\n")
        for entry in entries:
            line = next((n for n, line in enumerate(lines) if entry["file"].split("/", 1)[1] in line), None)
            headings = [text for text in lines[:line or 0] if re.match(r"#+ ", text)]
            # heading_number: as the guide counts them, 0 the title (see widgets/guide.py's Place)
            entry |= {"line": None if line is None else line + 1, "heading": headings[-1].lstrip("# ") if headings else None,
                      "heading_number": len(headings) - 1 if headings else None}
        listed += entries
    listed.sort(key=lambda entry: (entry["section"], entry["order"]))
    index = {"_note": "Every image in the lab guides and where it came from - written by game/lab_images.py, not read by the game.", "images": listed}
    (LABS / "images.json").write_text(json.dumps(index, indent=4, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(listed)} image(s) in all, {problems} problem(s)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
