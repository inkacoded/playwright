from pages.AceViva.quicksearch_page import QuickSearchVivaPage
from pages.Navigation.navigation_bar import NavigationPage
import pytest
#from pytest_testrail.plugin import pytestrail


# py.test -s -v tests/AceViva/adQuickSearchViva_test.py
# py.test -s -v  --headed tests/AceViva/adQuickSearchViva_test.py
# py.test -s -v --testrail --tr-config=configfiles/config.txt --tr-run-id=2007 tests/AceViva/adQuickSearchViva_test.py

@pytest.mark.usefixtures("one_time_set_up")
class TestAdQuickSearchViva:

    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up):
        self.page = one_time_set_up
        self.nav = NavigationPage(page=self.page)
        self.qsp = QuickSearchVivaPage(page=self.page)

    #@pytestrail.case('C1416440')
    def test_show_past_12_months_only_button(self):
        self.qsp.send_data_to_quicksearch("t-mobile")
        self.qsp.verify_quicksearch_results()
        self.nav.check_12_month_check_is_clicked()
        self.nav.click_12_month_checkbox()

    def test_verify_quicksearch_brand(self):
        self.qsp.verify_quicksearch_brand()

    def test_verify_quicksearch_title(self):
        self.qsp.verify_quicksearch_title()

    def test_verify_quicksearch_description(self):
        self.qsp.verify_quicksearch_description()

    def test_verify_quicksearch_product(self):
        self.qsp.verify_quicksearch_product()

    def test_verify_quicksearch_verbatim(self):
        self.qsp.verify_quicksearch_verbatim()

    def test_verify_quicksearch_transcription(self):
        self.qsp.verify_quicksearch_transcript()

    def test_clear_quick_search_results(self):
        self.qsp.clear_quicksearch_results()

    def test_lookup_ad_by_title(self):
        self.qsp.send_data_to_quicksearch("Te conozco: $35 Unlimited with Disney Bundle")
        self.qsp.verify_quicksearch_results()
        self.qsp.click_categories("title")
        self.qsp.verify_metadata("(SP) Te conozco: $35 Unlimited with Disney Bundle", "Verizon Wireless VIVA", "Verizon")
        self.qsp.uncheck_categories("title")
        self.qsp.clear_quicksearch_results()

    def test_lookup_ad_by_uuid(self):
        self.qsp.send_data_to_quicksearch("227f4f2e-0a95-47bf-af03-9c05da48fe99")
        self.qsp.verify_quicksearch_results()
        self.qsp.verify_metadata("(SP) Diferente", "Jeep VIVA","Grand Wagoneer")
        self.qsp.verify_tag("TV")
        self.qsp.verify_tag("Tier 1")
        self.qsp.clear_quicksearch_results()

    def test_lookup_ad_by_single_pid(self):
        self.qsp.send_data_to_quicksearch("JACK_JU18D")
        self.qsp.verify_quicksearch_results()
        self.qsp.verify_metadata("(SP) Dope", "Jack In The Box VIVA","Jack In The Box")
        self.qsp.verify_tag("TV")
        self.qsp.clear_quicksearch_results()

    def test_lookup_ad_by_multiple_pids(self):
        self.qsp.send_data_to_quicksearch("LKFC__HZ1PP JEEP_YBNTW JACK_JU18D")
        self.qsp.verify_quicksearch_results()
        self.qsp.click_categories("pid")
        self.qsp.verify_pid_list(3)
        self.qsp.uncheck_categories("pid")
        self.qsp.clear_quicksearch_results()

    def test_lookup_ad_by_product(self):
        self.qsp.send_data_to_quicksearch("Pixel 2")
        self.qsp.verify_quicksearch_results()
        self.qsp.click_categories("product")
        self.qsp.verify_product("Pixel 2")
        self.qsp.uncheck_categories("product")
        self.qsp.clear_quicksearch_results()
