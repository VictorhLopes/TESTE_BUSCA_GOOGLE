
from playwright.sync_api import Page

class GoogleImagesPage:
    def __init__(self, page: Page):
        self.page = page

    def open_images_tab(self):
        self.page.wait_for_load_state("domcontentloaded")
        selectors = ['a[aria-label="Imagens"]','a[href*="tbm=isch"]','text=Imagens']
        for sel in selectors:
            try:
                loc = self.page.locator(sel)
                if loc.count() > 0:
                    loc.first.click()
                    return
            except Exception:
                pass
        raise RuntimeError("Aba Imagens não encontrada.")

    def screenshot_trophy(self, output_path: str):
        self.page.wait_for_selector('img', timeout=15000)
        candidate_selectors = ['img[alt*="taça" i]','img[alt*="troféu" i]','img[alt*="copa do mundo" i]','img']
        target = None
        for sel in candidate_selectors:
            loc = self.page.locator(sel)
            if loc.count() > 0:
                target = loc.first
                break
        if target is None:
            raise RuntimeError("Nenhuma imagem encontrada.")
        try:
            target.scroll_into_view_if_needed()
            target.click(timeout=5000)
            self.page.wait_for_selector('img.n3VNCb', timeout=8000)
            viewer_img = self.page.locator('img.n3VNCb').first
            viewer_img.scroll_into_view_if_needed()
            viewer_img.screenshot(path=output_path)
            return
        except Exception:
            pass
        target.scroll_into_view_if_needed()
        target.screenshot(path=output_path)
