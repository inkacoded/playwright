from pages.AceViva.aceviva_page import AceVivaPage
import pytest
# from pytest_testrail.plugin import pytestrail


# py.test -s -v tests/AceViva/brandlist_test.py
# py.test -s -v  --headed tests/AceViva/brandlist_viva_test.py

'''Test Scenarios Covered:
1. create a new brandlist using select all - done
2. edit the brandlist from multiple brands to one brand - done
3. verify brandlist counts - done
4. verify that active brandlist counts update when selecting/deselecting brands - done
'''

@pytest.mark.usefixtures("one_time_set_up")
class TestBrandListViva:

    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up):
        self.page = one_time_set_up
        self.avp = AceVivaPage(page=self.page)

#    @pytestrail.case('C1416441')
    def test_brand_list_creation(self):
        # self.avp.click_clear_ads()
        self.avp.click_create_brand_list()
        self.avp.name_brand_list(brand_list_name="VivaAutomatedTest")
        self.avp.click_viva_automotive_industry()
        self.avp.click_viva_automotive_cat()
        self.avp.click_viva_non_lux_sub_cat()
        self.avp.click_select_all()
        self.avp.click_save_brand_list_button()
      #  self.avp.check_brand_list_saved(brand_list_name="VivaAutomatedTest")

    # def test_brand_list_count(self):
    #     self.avp.check_brandlist_count(count=17)

    def test_brand_only(self):
        self.avp.select_brandlist_only("1/17")

    def test_brand_all(self):
        self.avp.select_brandlist_all("17")

    def test_brand_list_edit(self):
        self.avp.click_edit_brandlist()
        self.avp.click_deselect_all()

        #searching new brand to replace the old brands
        self.avp.search_brand("Honda VIVA")
        self.avp.viva_honda_brand.click()
        self.avp.click_select_all()
        self.avp.clear_brand_search_field()

        #rename brandlist
        self.avp.name_brand_list(brand_list_name="VivaAutomatedTestEdited")
        self.avp.click_save_brand_list_button()
        self.avp.check_brand_list_saved(brand_list_name="VivaAutomatedTestEdited")

    def test_brand_list_delete(self):
        self.avp.delete_brandlist()
        self.avp.check_brand_list_deleted(brand_list_name="VivaAutomatedTestEdited")


