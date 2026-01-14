
from playwright.sync_api import Page

class GoogleHomePage:
    URL = "https://www.google.com/?hl=pt-BR"

    def __init__(self, page: Page):
        self.page = page

    def goto(self):
        self.page.goto(self.URL)
        try:
            self.page.get_by_role("button", name="Aceitar tudo").click(timeout=3000)
        except Exception:
            pass

    def search(self, query: str):
        selectors = ['textarea[name="q"]','input[name="q"]','#APjFqb']
        field = None
        for sel in selectors:
            loc = self.page.locator(sel)
            if loc.count() > 0:
                field = loc.first
                break
        if field is None:
            raise RuntimeError("Campo de pesquisa não encontrado.")
        field.click()
        field.fill("")
        field.type(query)
        field.press("Enter")
