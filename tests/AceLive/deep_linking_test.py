from pages.AceLive.acelive_page import AceLivePage
from pages.AceLive.deeplinking import DeeplinkingPage
from pages.Login.login_page import LoginPage
from pages.Navigation.navigation_bar import NavigationPage
from playwright.sync_api import expect
import pytest


# py.test -s -v tests/AceLive/profile_test.py

# py.test -s -v tests/AceLive/deep_linking_test.py
# py.test -s -v  --headed tests/AceLive/deep_linking_test.py
# py.test -s -v  --headed --slowmo   tests/AceLive/deep_linking_test.py

# py.test -s -v --testrail --tr-config=configfiles/config.txt --tr-run-id=2007 tests/AceViva/adQuickSearchViva_test.py

@pytest.mark.usefixtures("one_time_set_up")
class TestDeepLinking:
    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up, yaml_config):
        self.page = one_time_set_up
        self.alp = AceLivePage(page=self.page)
        self.lp = LoginPage(page=self.page)
        self.np = NavigationPage(page=self.page)
        self.dlp = DeeplinkingPage(page=self.page)
        self.test_data = yaml_config("profile.yaml")

    def test_click_Media_Measurement(self):

        self.alp.send_data_quick_search("79285762-8a7d-42cd-a4fa-66c335a3cbfd")
        self.alp.click_quick_search_ad()
        self.np.click_on_adselection_done()

        self.dlp.click_on_deep_linking_view()
        self.dlp.click_on_abe_house()
        self.dlp.verify_ispot_redirect_link(self.page,"Max TV Spot, 'Coming in 2025' Song by Power-Haus")
        self.dlp.redirect_back_to_ace()
        self.np.click_on_clear_ads_button()

    def test_click_ispot_id(self):

        self.alp.send_data_quick_search("598c6870-765b-4cc1-8e89-8d1d5a5e99dd")
        self.alp.click_quick_search_ad()
        self.np.click_on_adselection_done()

        self.page.get_by_role("link", name="5310556").click()
        self.dlp.verify_ispot_redirect_link(self.page, "Hyundai Getaway Sales Event TV Spot, 'The Temptation' [T2]")
        self.dlp.redirect_back_to_ace()
        self.np.click_on_clear_ads_button()

    def test_40_ads_case(self):

        self.alp.click_target_audiences_tab()
        self.alp.change_date_filter(1)
        self.dlp.activate_40_ads()
        self.np.click_on_adselection_done()
        self.np.click_active_ad_list_button()

        #wait until active ad list is updated to 40 ads
        self.dlp.verify_40_ads_active_items_count()

        #get the previous ad uuids for comparison
        first_ad = self.np.get_first_active_ad_uuid()
        last_ad = self.np.get_last_active_ad_uuid()
        self.np.clear_esc_active_ad_list()

        #get ad from ispot to be the 41st ad
        self.np.goto_media_measurement()
        self.dlp.search_specfic_brand_on_media_measurement(self.page,"McDonald's")

        #get the new ad uuids for comparison
        self.np.click_active_ad_list_button()

        new_first_ad = self.np.get_first_active_ad_uuid()
        new_second_ad = self.np.get_2nd_active_ad_uuid()
        new_last_ad = self.np.get_last_active_ad_uuid()
        self.np.clear_esc_active_ad_list()

        '''
        Verify that the deep linking ispot ad is the first ad.
        All the ads position is shifted by 1. Where the last ad is removed.
        '''
        assert first_ad != new_first_ad
        assert first_ad == new_second_ad
        assert last_ad != new_last_ad

