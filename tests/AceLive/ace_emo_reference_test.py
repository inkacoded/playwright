from pages.Navigation.navigation_bar import NavigationPage
from pages.Navigation.ace_emo_reference import EmoReferencePage
import pytest


# DEBUG=pw:api pytest -s tests/Settings_Help/ace_emo_reference.py --headed --slowmo=300

@pytest.mark.usefixtures("one_time_set_up")
class TestAceEmoRef:

    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up):
        self.page = one_time_set_up
        self.nav = NavigationPage(page=self.page)
        self.erp = EmoReferencePage(page=self.page)

    @pytest.mark.regression
    @pytest.mark.dependency(name="popup_ok")
    @pytest.mark.test_key("CTC-4489")
    def test_emo_ref_popup(self):
        self.nav.click_information_menu()
        self.nav.click_ace_emo_ref()
        self.erp.verify_ace_pop_up()
        self.erp.verify_num_of_emos()

    @pytest.mark.regression
    @pytest.mark.dependency(depends=["popup_ok"])
    @pytest.mark.test_key("CTC-37")
    def test_emo_subcategories(self):
        self.erp.verify_brandfail_subcategories()
        self.erp.verify_conscience_subcategories()
        self.erp.verify_credible_subcategories()
        self.erp.verify_hate_subcategories()
        self.erp.verify_heart_subcategories()
        self.erp.verify_humor_subcategories()
        self.erp.verify_logical_humor_subcategories()
        self.erp.verify_sensible_categories()
        self.erp.verify_unconventional_categories()
        self.erp.verify_helpful_categories()
        self.erp.verify_striking_categories()
        self.erp.verify_adfail_categories()
        self.erp.verify_adtastic_categories()
        self.erp.verify_craving_categories()
        self.erp.verify_hook_categories()
        self.erp.verify_pg13_categories()
        self.erp.verify_visceral_categories()

