from pages.AceLive.acelive_page import AceLivePage
import pytest


# py.test -s -v tests/AceLive/brandlist_test.py

@pytest.mark.usefixtures("one_time_set_up")
class TestBrandList:

    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up):
        self.page = one_time_set_up
        self.alp = AceLivePage(page=self.page)

    @pytest.mark.smoke
    @pytest.mark.dependency(name="brand_list_creation_ok")
    @pytest.mark.test_key("CTC-38")
    def test_brand_list_creation(self):
        self.alp.click_create_brand_list()
        self.alp.name_brand_list(brand_list_name="myAutomatedTest")

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["brand_list_creation_ok"], name="search_brand_ok")
    @pytest.mark.test_key("CTC-39")
    def test_search_for_brands(self):
        self.alp.search_brand("Skittles")
        self.alp.click_brand_searched("Skittles")
        self.alp.clear_brand_search_field()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["search_brand_ok"], name="select_industry_ok")
    @pytest.mark.test_key("CTC-41")
    def test_select_industry(self):
        self.alp.click_beverage_alcoholic_industry()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["select_industry_ok"], name="select_brand_ok")
    @pytest.mark.test_key("CTC-42")
    def test_select_brand(self):
        self.alp.click_liquor_sub_brand()
        self.alp.click_brand_right_arrow()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["select_brand_ok"], name="deselect_brand_ok")
    @pytest.mark.test_key("CTC-44")
    def test_deselect_brand(self):
        self.alp.click_brand_left_arrow()
        self.alp.click_brand_right_arrow()
        self.alp.click_save_brand_list_button()
        self.alp.check_brand_list_saved(brand_list_name="myAutomatedTest")

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["deselect_brand_ok"], name="brand_edit_ok")
    @pytest.mark.test_key("CTC-40")
    def test_brand_edit(self):
        self.alp.click_brand_edit_btn(brand_name="myAutomatedTest")
        self.alp.clear_brand_list_name()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["brand_edit_ok"], name="edit_brand_list_ok")
    @pytest.mark.test_key("CTC-46")
    def test_edit_brand_list_name(self):
        self.alp.name_brand_list(brand_list_name="automationEdited")

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["edit_brand_list_ok"], name="remove_brand_ok")
    @pytest.mark.test_key("CTC-43")
    def test_remove_brand(self):
        self.alp.remove_brand(5)
        self.alp.click_save_brand_list_button()
        self.alp.check_brand_list_saved(brand_list_name="automationEdited")

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["remove_brand_ok"], name="brand_deletion_ok")
    @pytest.mark.test_key("CTC-45")
    def test_brand_deletion(self):
        self.alp.click_brand_delete_btn(brand_name="automationEdited")
        self.alp.check_brand_list_deletion(brand_name="automationEdited")
