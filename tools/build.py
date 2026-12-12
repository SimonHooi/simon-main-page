"""Rebuild simon-hooi-cv.pdf and og.png from tools/cv.html and tools/og.html.

Needs Playwright for Python (pip install playwright). Set CHROMIUM to a Chromium
executable if Playwright's own browser isn't installed.
Run from anywhere: python tools/build.py
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

here = Path(__file__).resolve().parent
site = here.parent

with sync_playwright() as p:
    exe = os.environ.get("CHROMIUM")
    browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
    page = browser.new_page()
    page.goto((here / "cv.html").as_uri(), wait_until="networkidle")
    page.pdf(path=str(site / "simon-hooi-cv.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
    page = browser.new_page(viewport={"width": 1200, "height": 630})
    page.goto((here / "og.html").as_uri(), wait_until="networkidle")
    page.screenshot(path=str(site / "og.png"))
    browser.close()
print("Built simon-hooi-cv.pdf and og.png")
