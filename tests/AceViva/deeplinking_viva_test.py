from pages.AceViva.quicksearch_page import QuickSearchVivaPage
from pages.Navigation.navigation_bar import NavigationPage
from pages.AceViva.aceviva_page import AceVivaPage
from pages.AceViva.deeplinking_viva import DeeplinkingVivaPage
import pytest
from pytest_testrail.plugin import pytestrail


# py.test -s -v tests/AceViva/adQuickSearchViva_test.py
# py.test -s -v  --headed tests/AceViva/deeplinking_viva_test.py

# py.test -s -v  --headed tests/AceViva/deeplinking_viva_test.py --slowmo

# py.test -s -v --testrail --tr-config=configfiles/config.txt --tr-run-id=2007 tests/AceViva/adQuickSearchViva_test.py

@pytest.mark.usefixtures("one_time_set_up")
class TestDeepLinkingViva:

    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up,yaml_config):
        self.page = one_time_set_up
        self.qsp = QuickSearchVivaPage(page=self.page)
        self.np = NavigationPage(page=self.page)
        self.dlp = DeeplinkingVivaPage(page=self.page)
        self.avp = AceVivaPage(page=self.page)
        self.test_data = yaml_config("deep_linking.yaml")

    def test_click_Media_Measurement(self):

        self.qsp.send_data_to_quicksearch(self.test_data["ACEVIVA"]["SPANISH_AD_1"])
        self.qsp.click_on_first_quick_search_ad()
        self.np.click_on_adselection_done()

        self.dlp.click_on_deep_linking_view()
        self.dlp.click_on_abe_house()
        self.dlp.verify_ispot_redirect_link(self.page, self.test_data["ACEVIVA"]["SPANISH_AD_1_TITLE"])
        self.dlp.redirect_back_to_ace()
        self.np.click_on_clear_ads_button()

    def test_click_ispot_id(self):

        self.qsp.send_data_to_quicksearch(self.test_data["ACEVIVA"]["SPANISH_AD_2"])
        self.qsp.click_on_first_quick_search_ad()
        self.np.click_on_adselection_done()

        self.page.get_by_role("link", name=self.test_data["ACEVIVA"]["SPANISH_ISPOT_ID"]).click()
        self.dlp.verify_ispot_redirect_link(self.page, self.test_data["ACEVIVA"]["SPANISH_AD_2_TITLE"])
        self.dlp.redirect_back_to_ace()
        self.np.click_on_clear_ads_button()

    def test_40_ads_case(self):

        self.avp.click_target_audiences_tab()
        self.avp.change_date_filter(1)
        self.dlp.activate_40_ads()
        self.np.click_on_adselection_done()
        self.np.click_active_ad_list_button()

        # # wait until active ad list is updated to 40 ads
        self.dlp.verify_40_ads_active_items_count()

        # get the previous ad uuids for comparison
        first_ad = self.np.get_first_active_ad_uuid()
        last_ad = self.np.get_last_active_ad_uuid()
        self.np.clear_esc_active_ad_list()

        # get ad from ispot to be the 41st ad
        self.np.goto_media_measurement()
        self.dlp.search_specfic_brand_on_media_measurement(self.page, self.test_data["ACEVIVA"]["SPANISH_BRAND"])
        self.dlp.apply_spanish_filter()
        self.dlp.click_on_first_creative_on_ispot()
        self.dlp.click_Go_to_Ace_Viva_link()

        # get the new ad uuids for comparison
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
