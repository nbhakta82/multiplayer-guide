"""Take the screenshots used by the guide and the video, from public pages only (signed out, nothing private).

    python capture_screens.py            # writes assets/screens/*.png and boxes.json, and copies to ../../Website/screens

Needs Google Chrome, playwright and Pillow. Never point this at a private project or at pages that show a colleague's name.
"""
import json
import shutil
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

SRC = Path(__file__).resolve().parent
OUT = SRC / "assets" / "screens"
SITE = SRC.parent.parent / "Website" / "screens"
REPO = "https://github.com/nbhakta82/example-project"
W, H = 1280, 800
HIDE = ".js-consent-banner, .flash-full, [data-testid='signup-prompt'], .signup-prompt-bg { display: none !important; }"

# A temporary, made-up project (the multiplayer starter), deleted after these were taken on 28 December 2026. To take
# them again, make such a project first. name: (address, [(box name, selector)], what to scroll to first)
SHOTS = {
    "project": (REPO, [], None),
    "checkout": (REPO + "/issues/5", [("title", "h1")], None),
    "change": (REPO + "/pull/4", [("title", "h1")], None),
    "diff": (REPO + "/pull/4/files", [], None),
    "history": (REPO + "/commits/main", [], None),
}
# Places a selector does not find reliably, measured on the saved picture (percent of width and height)
FIXED = {"project": {"issues": [8.4, 16.8, 7.4, 2.5], "pulls": [17.7, 16.8, 8.7, 2.5]},
         "change": {"merged": [2.5, 67.2, 7.5, 9.0]}}
# Only the top of these pages: the title and the state, readable on a phone
CROP = {"checkout": 360, "change": 360, "history": 560, "diff": 640}
# Then cut from the saved picture (pixels): GitHub's dark sign-up header at the top, half-shown comments at the bottom
TOP = 104
BOTTOM = {"checkout": 450, "change": 480}


def cut(name, marks, folder=OUT):
    """Cut the header (and any bottom) off a saved picture and move its boxes to match."""
    picture = Image.open(folder / f"{name}.png")
    width, height = picture.size
    bottom = BOTTOM.get(name, height)
    picture.crop((0, TOP, width, bottom)).save(folder / f"{name}.png")
    for box in marks.values():
        box[1], box[3] = round((box[1] * height / 100 - TOP) / (bottom - TOP) * 100, 2), round(box[3] * height / (bottom - TOP), 2)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    SITE.mkdir(parents=True, exist_ok=True)
    boxes, missing = {}, []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
        for name, (address, marks, scroll) in SHOTS.items():
            page.goto(address, wait_until="load", timeout=60000)
            page.wait_for_timeout(2500)
            page.add_style_tag(content=HIDE)
            if scroll:
                page.locator(scroll).first.evaluate("e => e.scrollIntoView({block: 'center'})")
            page.wait_for_timeout(1500)
            boxes[name] = dict(FIXED.get(name, {}))
            height = CROP.get(name, H)
            for label, selector in marks:
                found = page.locator(selector).first
                box = found.bounding_box() if found.count() else None
                if box and 0 <= box["y"] < height:
                    boxes[name][label] = [round(box["x"] / W * 100, 2), round(box["y"] / height * 100, 2),
                                          round(box["width"] / W * 100, 2), round(box["height"] / height * 100, 2)]
                else:
                    missing.append(f"{name}:{label}")
            page.screenshot(path=OUT / f"{name}.png", clip={"x": 0, "y": 0, "width": W, "height": height})
            cut(name, boxes[name])
            shutil.copy(OUT / f"{name}.png", SITE / f"{name}.png")
        browser.close()
    (OUT / "boxes.json").write_text(json.dumps(boxes, indent=1))
    print("saved", len(SHOTS), "screens; not found:", missing or "nothing")


if __name__ == "__main__":
    main()
