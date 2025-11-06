from pages.AceLive.acelive_page import AceLivePage
from pages.Navigation.navigation_bar import NavigationPage
import pytest


# DEBUG=pw:api pytest -s tests/AceLive/adQuickSearch_test.py --headed --slowmo=300

@pytest.mark.usefixtures("one_time_set_up")
class TestAdQuickSearch:

    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up):
        self.page = one_time_set_up
        self.alp = AceLivePage(page=self.page)
        self.nav = NavigationPage(page=self.page)

    @pytest.mark.smoke
    @pytest.mark.dependency(name="ad_search_ok")
    @pytest.mark.test_key("CTC-63")
    def test_quick_ad_search(self):
        self.alp.send_data_quick_search("GoodRx")
        self.alp.verify_show_past_12_month_is_checked()
        self.alp.click_12_month_box()
        self.alp.verify_quick_search_result_appears()
        self.page.wait_for_load_state()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["ad_search_ok"], name="title_ok")
    @pytest.mark.test_key("CTC-65")
    def test_quick_ad_search_title(self):
        self.alp.quick_ad_verify_title()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["title_ok"], name="verbatim_ok")
    @pytest.mark.test_key("CTC-66")
    def test_quick_ad_search_verbatim(self):
        self.alp.quick_ad_verify_verbatim()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["verbatim_ok"], name="description_ok")
    @pytest.mark.test_key("CTC-67")
    def test_quick_ad_search_description(self):
        self.alp.quick_ad_verify_description()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["description_ok"], name="product_ok")
    @pytest.mark.test_key("CTC-68")
    def test_quick_ad_search_product(self):
        self.alp.quick_ad_verify_product()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["product_ok"], name="brand_ok")
    @pytest.mark.test_key("CTC-69")
    def test_quick_ad_search_brand(self):
        self.alp.quick_ad_verify_brand()

    def get_ad_data(self):
        ad_title = self.alp.get_quick_search_ad_title_text()
        brand_text = self.alp.get_quick_search_ad_brand_text()
        # product_text = self.alp.get_quick_search_ad_product_text()
        score_text = self.alp.get_quick_search_ad_score_text()
        ad_date_text = self.alp.get_quick_search_ad_date_text()
        badge_lst = self.alp.get_ad_badges(self.alp.quick_search_ad_badges)
        return {'title': ad_title, 'brand': brand_text, 'score': score_text,
                'date': ad_date_text, 'badges': badge_lst}

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["brand_ok"])
    @pytest.mark.test_key("CTC-64")
    def test_click_quick_ad(self):
        ad_data = self.get_ad_data()
        self.alp.click_quick_search_ad()
        self.alp.click_ad_selection_done()
        self.alp.verify_ad_selected()
        self.alp.verify_ad_data_matches(ad_data)

