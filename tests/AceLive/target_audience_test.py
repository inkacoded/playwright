from pages.AceLive.acelive_page import AceLivePage
from pages.AceLive.target_audience import TargetAudience
import pytest


# py.test -s -v tests/AceLive/target_audience_test.py

@pytest.mark.usefixtures("one_time_set_up")
class TestBrandList:

    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up):
        self.page = one_time_set_up
        self.alp = AceLivePage(page=self.page)
        self.tap = TargetAudience(page=self.page)

    @pytest.mark.regression
    @pytest.mark.dependency(name="target_audience_creation_ok")
    def test_target_audience_creation(self):
        self.tap.click_ta_menu()
        self.tap.click_ta_tool()
        self.tap.verify_ta_menu_is_opened()
        self.tap.click_create_new_button()
        self.tap.verify_ta_ad_scope_title()
        self.tap.verify_ta_ad_scope_options()
        self.tap.verify_ta_hierarchy_list()
        self.tap.select_hierarchy()
        self.tap.click_add_item()
        self.tap.click_select_sample_button()
        self.tap.click_review_n_save()
        self.tap.enter_ta_name()
        self.tap.click_save_n_apply()
        self.tap.verify_ta_active()

    @pytest.mark.regression
    @pytest.mark.dependency(depends=["target_audience_creation_ok"], name="view_target_audience_ok")
    def test_view_target_audience(self):
        self.tap.click_ta_menu()
        self.tap.click_ta_tool()
        self.tap.verify_ta_menu_is_opened()
        self.tap.click_ta_under_test_preview()
        self.tap.verify_preview_menu_msg()
        self.tap.verify_view_hierarchy()
        self.tap.close_ta_view_menu()

    @pytest.mark.regression
    @pytest.mark.dependency(depends=["view_target_audience_ok"])
    def test_delete_target_audience(self):
        self.tap.click_ta_menu()
        self.tap.click_ta_tool()
        self.tap.verify_ta_menu_is_opened()
        self.tap.delete_ta()
