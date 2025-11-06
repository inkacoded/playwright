import pytest
from playwright.sync_api import expect

class DeeplinkingVivaPage:

    def __init__(self, page):
        # deep linking
        self.ispot_creative_view = page.locator("//a[@data-id='nav_table_creative_assessment']")
        self.ace_deep_linking_view = page.get_by_test_id("PodHeader_mediaMeasurement_link")
        self.abe_house_button = page.get_by_role("button", name="Abe's Chow House")
        self.ispot_media_measurement_link = page.get_by_role("link", name="Media Measurement")
        self.ispot_creatives_link = page.get_by_role("link", name="Creatives")
        self.ad_loading_icon = page.locator("//div[@class='header']//span[@data-bind='text:numberOfAds']")
        self.select_all_button = page.get_by_role("button", name="Select All")
        self.close_button = page.get_by_role("button", name="Close")
        self.search = page.get_by_placeholder("Search...")
        self.active_items_count = page.locator("//span[@class='activeItems__count']")
        self.go_to_ace_viva_link = page.get_by_role("link", name="Go to Ace Viva")

        #Spanish filter
        self.ispot_filter_button = page.get_by_role("button", name="Filter")
        self.ispot_add_filter_link = page.locator("//a[@data-id='filter_add']")
        self.ispot_Select_A_Filter_textbox = page.locator("a").filter(has_text ="Select A Filter")
        self.ispot_language_placeholder = page.get_by_role("listitem").filter(has_text="Language")
        self.ispot_Spanish_placeholder = page.get_by_role("listitem").filter(has_text="Spanish")
        self.ispot_language_textbox = page.get_by_role("textbox")
        self.ispot_Apply_button = page.get_by_role("button", name="Apply")

    def activate_40_ads(self):
        while self.ad_loading_icon.text_content() == "Loading":
            self.ad_loading_icon.text_content()
        self.select_all_button.click()
        self.close_button.click()

    def verify_ispot_redirect_link(self, page, ad_title):
        page.get_by_text("Spot Overview")
        _locator = page.locator("#v-pills-other").get_by_text(ad_title)
        expect(_locator).to_be_visible()

    def search_specfic_brand_on_media_measurement(self,page, brand):
        self.search.click()
        self.search.fill(brand)
        page.get_by_role("link", name=brand, exact=True).click()
        self.ispot_media_measurement_link.click()
        self.ispot_creatives_link.click()

    def click_on_first_creative_on_ispot(self):
        self.ispot_creative_view.nth(0).click()

    def click_on_deep_linking_view(self):
        self.ace_deep_linking_view.click()

    def click_on_ispot_media_measurement(self):
        self.ispot_media_measurement_link.click()

    def click_on_ispot_creatives(self):
        self.ispot_creatives_link.click()

    def click_on_abe_house(self):
        self.abe_house_button.click()

    def redirect_back_to_ace(self):
        self.click_on_ispot_media_measurement()
        self.click_on_ispot_creatives()
        self.click_on_first_creative_on_ispot()
        self.click_Go_to_Ace_Viva_link()

    def verify_40_ads_active_items_count(self):
        expect(self.active_items_count).to_contain_text("40")
    def click_Go_to_Ace_Viva_link(self):
        self.go_to_ace_viva_link.click()

    def click_ispot_filter_button(self):
        self.ispot_filter_button.click()

    def click_ispot_add_filter_link(self):
        self.ispot_add_filter_link.click()

    def click_ispot_Select_A_Filter_textbox(self):
        self.ispot_Select_A_Filter_textbox.click()

    def click_ispot_language_placeholder(self):
        self.ispot_language_placeholder.click()

    def click_ispot_Spanish_placeholder(self):
        self.ispot_Spanish_placeholder.click()

    def click_ispot_Apply_button(self):
        self.ispot_Apply_button.click()

    def click_ispot_language_textbox(self):
        self.ispot_language_textbox.click()

    def apply_spanish_filter(self):
        self.click_ispot_filter_button()
        self.click_ispot_add_filter_link()
        self.click_ispot_Select_A_Filter_textbox()
        self.click_ispot_language_placeholder()
        self.click_ispot_language_textbox()
        self.click_ispot_Spanish_placeholder()
        self.click_ispot_Apply_button()
