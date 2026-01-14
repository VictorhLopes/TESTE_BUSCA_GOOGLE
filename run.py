
from playwright.sync_api import sync_playwright
from src.pages.google_home_page import GoogleHomePage
from src.pages.google_images_page import GoogleImagesPage

def main():
    screenshot_path = "screenshots/taca_copa_do_mundo.png"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(locale="pt-BR")
        page = context.new_page()

        home = GoogleHomePage(page)
        home.goto()
        home.search("COPA DO MUNDO")

        images = GoogleImagesPage(page)
        images.open_images_tab()
        images.screenshot_trophy(screenshot_path)

        print(f"Screenshot salvo em: {screenshot_path}")

        context.close()
        browser.close()

if __name__ == "__main__":
    main()
