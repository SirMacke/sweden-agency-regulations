#!/usr/bin/env python3
"""Serve site/ on loopback and capture one desktop/phone full-page composite.

Usage: .venv/bin/python tools/screenshot.py build/site-draft.png [--max-height 1800] [--dark]
"""
import argparse
import io
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def capture(scheme="light"):
    handler = partial(SimpleHTTPRequestHandler, directory=str(ROOT / "site"))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f"http://127.0.0.1:{server.server_port}/"
            with sync_playwright() as p:
                browser = p.chromium.launch()
                result = []
                for width, height in ((1440, 900), (390, 844)):
                    page = browser.new_page(viewport={"width": width, "height": height},
                                            device_scale_factor=1, color_scheme=scheme)
                    errors = []
                    page.on("pageerror", lambda err: errors.append(str(err)))
                    page.goto(url, wait_until="networkidle")
                    page.evaluate("document.fonts.ready")
                    png = page.screenshot(full_page=True, animations="disabled")
                    if errors:
                        raise RuntimeError(f"Page errors at {width}px: {errors}")
                    result.append(Image.open(io.BytesIO(png)).convert("RGB"))
                    page.close()
                browser.close()
                return result
        finally:
            server.shutdown()
            thread.join()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--max-height", type=int, help="crop each shot to this many pixels from the top")
    parser.add_argument("--dark", action="store_true", help="emulate prefers-color-scheme: dark")
    args = parser.parse_args()
    images = capture("dark" if args.dark else "light")
    if args.max_height:
        images = [im.crop((0, 0, im.width, min(im.height, args.max_height))) for im in images]
    gap, header = 16, 44
    canvas = Image.new("RGB", (sum(im.width for im in images) + gap * 3,
                               max(im.height for im in images) + header + gap), "#eee")
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.load_default(size=20)
    x = gap
    for label, im in zip(("Desktop - 1440 px", "Phone - 390 px"), images):
        draw.text((x, 10), label, fill="black", font=font)
        canvas.paste(im, (x, header))
        x += im.width + gap
    args.output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(args.output)
    print(f"{args.output}: {canvas.width} × {canvas.height}")


if __name__ == "__main__":
    main()
