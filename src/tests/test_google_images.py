
import os
from playwright.sync_api import sync_playwright
from src.pages.google_home_page import GoogleHomePage
from src.pages.google_images_page import GoogleImagesPage

def test_google_images_screenshot(tmp_path):
    output = tmp_path / "taca.png"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(locale="pt-BR")
        page = context.new_page()

        home = GoogleHomePage(page)
        home.goto()
        home.search("COPA DO MUNDO")

        images = GoogleImagesPage(page)
        images.open_images_tab()
        images.screenshot_trophy(str(output))

        assert os.path.exists(output)

        context.close()
        browser.close()
