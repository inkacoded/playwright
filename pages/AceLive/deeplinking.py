import pytest
from playwright.sync_api import expect
from pages.Navigation.navigation_bar import NavigationPage
class DeeplinkingPage:

    def __init__(self, page):
        # deep linking
        self.ispot_creative_view = page.locator("//a[@data-id='nav_table_creative_assessment']")
        self.ace_deep_linking_view = page.get_by_test_id("PodHeader_mediaMeasurement_link")
        self.abe_house_button = page.get_by_role("button", name="Abe's Chow House")
        self.ispot_media_measurement_link = page.get_by_role("link", name="Media Measurement")
        self.ispot_creatives_link = page.get_by_role("link", name="Creatives")
        self.deep_linking_viva_link = page.get_by_role("link", name="Go to Ace Viva")
        self.ad_loading_icon = page.locator("//div[@class='header']//span[@data-bind='text:numberOfAds']")
        self.select_all = page.get_by_role("button", name=" Select All")
        self.close = page.get_by_role("button", name="Close")
        self.search = page.get_by_placeholder("Search...")
        self.active_items_count = page.locator("//span[@class='activeItems__count']")

    def activate_40_ads(self):
        while self.ad_loading_icon.text_content() == "Loading":
            self.ad_loading_icon.text_content()
        self.select_all.click()
        self.close.click()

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
        self.click_on_first_creative_on_ispot()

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

    def click_on_deep_linking_viva(self):
        self.deep_linking_viva_link.click()

    def redirect_back_to_ace(self):
        self.click_on_ispot_media_measurement()
        self.click_on_ispot_creatives()
        self.click_on_first_creative_on_ispot()

    def verify_40_ads_active_items_count(self):
        expect(self.active_items_count).to_contain_text("40")
