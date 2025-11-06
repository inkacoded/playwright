from pages.AceLive.acelive_page import AceLivePage
from pages.Navigation.navigation_bar import NavigationPage
import pytest


@pytest.mark.usefixtures("one_time_set_up")
class TestAdSelection:
    #  pytest -s tests/AceLive/adSelection_test.py --headed
    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up):
        self.page = one_time_set_up
        self.alp = AceLivePage(page=self.page)
        self.nav = NavigationPage(page=self.page)

    @pytest.mark.smoke
    @pytest.mark.dependency(name="ad_selection_tab_ok")
    @pytest.mark.test_key("CTC-47")
    def test_in_market_ad_selection_filter(self):
        self.alp.click_target_audiences_tab()
        self.alp.change_date_filter(date=1)

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["ad_selection_tab_ok"], name="in_market_ad_selection_ok")
    @pytest.mark.test_key("CTC-52")
    def test_in_market_ad_selection(self):
        self.alp.click_in_market_checkbox()
        self.alp.verify_result_list()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["in_market_ad_selection_ok"], name="private_ads_ok")
    @pytest.mark.test_key("CTC-53")
    def test_private_ads_selection_filter(self):
        self.alp.click_public_checkbox()
        self.alp.verify_result_list()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["private_ads_ok"], name="public_ads_ok")
    @pytest.mark.test_key("CTC-48")
    def test_public_ads_selection_filter(self):
        self.alp.click_private_checkbox()
        self.alp.verify_result_list()
        self.alp.click_private_checkbox()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["public_ads_ok"], name="select_ads_ok")
    @pytest.mark.test_key("CTC-51")
    def test_public_ads_select_and_deselect(self):
        self.alp.click_first_available_ad()
        self.alp.verify_selected_ads_count(num=1)
        self.alp.click_first_available_ad()
        self.alp.verify_selected_ads_count(num=0)



    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["select_ads_ok"], name="air_date_sorting_ok")
    @pytest.mark.test_key("CTC-54")
    def test_air_date_sorting_ads_in_ad_selection(self):
        self.alp.click_air_date_option()
        self.alp.verify_result_list()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["air_date_sorting_ok"], name="air_date_sorting_cont_ok")
    @pytest.mark.test_key("CTC-49")
    def test_air_date_sorting_ads_cont(self):
        toggle_status = self.alp.get_sort_toggle_status()
        if toggle_status != "Ascending":
            self.alp.click_sort_toggle()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["air_date_sorting_cont_ok"], name="air_date_sorting_list_ok")
    @pytest.mark.test_key("CTC-50")
    def test_air_date_sorting_ads_list(self):
        self.alp.verify_result_list()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["air_date_sorting_ok"], name="score_sorting_ok")
    @pytest.mark.test_key("CTC-55")
    def test_score_sorting_ads_in_ad_selection(self):
        self.alp.click_score_option()
        ad_count = self.alp.get_ad_selection_count()
        toggle_status = self.alp.get_sort_toggle_status()
        if toggle_status != "Ascending":
            self.alp.click_sort_toggle()
            self.alp.verify_result_list()
        self.alp.click_sort_toggle()
        self.alp.verify_result_list()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["score_sorting_ok"], name="title_sorting_ok")
    @pytest.mark.test_key("CTC-56")
    def test_title_sorting_ads_in_ad_selection(self):
        self.alp.click_title_option()
        toggle_status = self.alp.get_sort_toggle_status()
        if toggle_status != "Ascending":
            self.alp.click_sort_toggle()
            self.alp.verify_result_list()
        self.alp.click_sort_toggle()
        self.alp.verify_result_list()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["title_sorting_ok"], name="length_sorting_ok")
    @pytest.mark.test_key("CTC-57")
    def test_length_sorting_ads_in_ad_selection(self):
        self.alp.click_length_option()
        toggle_status = self.alp.get_sort_toggle_status()
        if toggle_status != "Ascending":
            self.alp.click_sort_toggle()
            self.alp.verify_result_list()
        self.alp.click_sort_toggle()
        self.alp.verify_result_list()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["length_sorting_ok"], name="product_sorting_ok")
    @pytest.mark.test_key("CTC-58")
    def test_product_sorting_ads_in_ad_selection(self):
        self.alp.click_product_option()
        toggle_status = self.alp.get_sort_toggle_status()
        if toggle_status != "Ascending":
            self.alp.click_sort_toggle()
            self.alp.verify_result_list()
        self.alp.click_sort_toggle()
        self.alp.verify_result_list()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["product_sorting_ok"], name="too_many_ads_ok")
    @pytest.mark.test_key("CTC-4468")
    def test_too_many_available_ads_in_ad_selection(self):
        ad_count = self.alp.get_ad_selection_count()
        if ad_count != "Too Many":
            self.alp.change_date_filter(date=5)
        self.alp.verify_result_list()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["too_many_ads_ok"], name="search_filter_options_ok")
    @pytest.mark.test_key("CTC-60")
    def test_search_filter_options_in_ad_selection(self):
        self.alp.click_search_filter_ad_selection()
        self.alp.verify_search_filter_search_options()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["search_filter_options_ok"], name="filter_option_selected")
    @pytest.mark.test_key("CTC-61")
    def test_filter_option_selected(self):
        if not self.alp.search_filter_menu_is_open():
            self.alp.click_search_filter_ad_selection()
        self.alp.click_auto_tier_1_filter()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["filter_option_selected"], name="filter_option_too_many_ok")
    @pytest.mark.test_key("CTC-59")
    def test_filter_option_too_many_ads(self):
        self.alp.check_ad_selection_is_too_many()
        self.alp.check_too_many_ads_warning()
