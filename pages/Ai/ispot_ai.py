from playwright.sync_api import expect


class AiPage:

    def __init__(self, page):
        self.page_obj = page
        self.message_input = page.locator("#messageInput")

    def verify_message_box(self):
        expect(self.message_input).to_be_visible()
