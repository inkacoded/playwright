from pages.AceLive.acelive_page import AceLivePage
from pages.AceLive.outcomes import AceOutcomes
from pages.Login.login_page import LoginPage
from pages.Navigation.navigation_bar import NavigationPage
import pytest


# py.test -s -v tests/AceLive/outcomes_test.py

@pytest.mark.usefixtures("one_time_set_up")
class TestOutcomes:

    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up, yaml_config):
        self.page = one_time_set_up
        self.alp = AceLivePage(page=self.page)
        self.ao = AceOutcomes(page=self.page)
        self.lp = LoginPage(page=self.page)
        self.np = NavigationPage(page=self.page)
        self.test_data = yaml_config("outcomes.yaml")

    @pytest.mark.regression
    @pytest.mark.dependency(name="outcomes_tab_ok")
    def test_outcomes_tab(self):
        self.alp.send_data_quick_search(self.test_data["ACELIVE"]["OPTIMAL_AD"])
        self.alp.verify_quick_search_result_appears()
        self.alp.click_quick_search_ad()
        self.alp.click_ad_selection_done()
        self.ao.click_outcomes_tab()
        self.ao.verify_outcomes_tab()
    #
    # @pytest.mark.regression
    # def test_simple_view(self):
    #     self.ao.verify_simple_chart_title()
    #     self.ao.verify_simple_view_x_axis()
    #     self.ao.verify_simple_view_y_axis()
    #     self.ao.verify_simple_view_legend()
    #     self.ao.return_p_value()
    #     self.ao.return_r_value()
    #
    # @pytest.mark.regression
    # def test_about_ace_outcomes(self):
    #     self.ao.verify_about_info()
    #
    # @pytest.mark.regression
    # def test_detailed_view(self):
    #     self.ao.click_detailed_view_button()
    #     self.ao.verify_detailed_chart_title()
    #     self.ao.verify_simple_view_y_axis()
    #     self.ao.verify_x_axis_detailed_view()
    #     self.ao.return_p_value()
    #     self.ao.return_r_value()
    #     self.ao.verify_simple_view_legend()
    #     self.ao.verify_simple_view_x_axis()
    #     self.ao.verify_x_axis_detailed_view_2()
    #     self.ao.verify_chart_messages()
    #
    # @pytest.mark.regression
    # def test_optimal_insights(self):
    #     self.ao.verify_optimal_insights_msg()
    #
    # @pytest.mark.regression
    # def test_not_enough_data_message(self):
    #     self.lp.delete_ads()
    #     self.alp.get_ad(self.test_data["ACELIVE"]["NOT_ENOUGH_DATA_AD"])
    #     self.ao.verify_not_enough_data_msg()
    #
    # @pytest.mark.regression
    # def test_no_purchase_intent(self):
    #     self.lp.delete_ads()
    #     self.alp.get_ad(self.test_data["ACELIVE"]["OLD_AD"])
    #     self.ao.verify_no_purchase_intent_msg()
    #
    # @pytest.mark.regression
    # def test_reconsider_insights(self):
    #     self.lp.delete_ads()
    #     self.alp.get_ad(self.test_data["ACELIVE"]["RECONSIDER_AD"])
    #     self.ao.verify_reconsider_insights_msg()
    #
    # @pytest.mark.regression
    # def test_room_to_improve_insights(self):
    #     self.lp.delete_ads()
    #     self.alp.get_ad(self.test_data["ACELIVE"]["ROOM_TO_IMPROVE_AD"])
    #     self.ao.verify_room_to_improve_insights_msg()
    #
    # @pytest.mark.regression
    # def test_inconclusive_insights(self):
    #     self.lp.delete_ads()
    #     self.alp.get_ad(self.test_data["ACELIVE"]["INCONCLUSIVE_AD"])
    #     self.ao.verify_inconclusive_insights_msg()

    @pytest.mark.regression
    @pytest.mark.dependency(depends=["outcomes_tab_ok"], name="age_slicing_ok")
    def test_age_slicing(self):
        self.ao.verify_barchart()
        self.alp.set_filter("age", "36")
        self.ao.verify_barchart()

    @pytest.mark.regression
    @pytest.mark.dependency(depends=["age_slicing_ok"], name="gender_slicing_ok")
    def test_gender_slicing(self):
        self.ao.verify_barchart()
        self.alp.set_filter("gender", "male")
        self.ao.verify_barchart()

    @pytest.mark.regression
    @pytest.mark.dependency(depends=["gender_slicing_ok"], name="income_slicing_ok")
    def test_income_slicing(self):
        self.ao.verify_barchart()
        self.alp.set_filter("hhi", "75k")
        self.ao.verify_barchart()

    # @pytest.mark.regression
    # def test_brand_view_simple_view(self):
    #     self.alp.click_brand_view()
    #     self.ao.click_outcomes_tab()
    #     self.ao.verify_brand_view_optimal_profile_title()
    #     self.ao.verify_about_info()
    #
    # @pytest.mark.regression
    # def test_brand_view_detailed_view(self):
    #     self.ao.click_detailed_view_in_brand_view()
    #     self.ao.verify_simple_chart_title()
    #     self.ao.verify_simple_view_y_axis()
    #     self.ao.verify_simple_view_x_axis()
    #     self.ao.verify_x_axis_detailed_view()
    #     self.ao.verify_brand_view_y_axis_scatterplot()
    #     self.alp.click_ad_view()
