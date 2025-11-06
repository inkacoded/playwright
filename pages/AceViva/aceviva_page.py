from playwright.sync_api import expect


class AceVivaPage:

    def __init__(self, page):

        #Variables:
        _brandlist = "VivaAutomatedTest"
        _brandlist_edit = "VivaAutomatedTestEdited"

        #Locators:
        _brandlist_button = "css=i[class='fa fa-plus-square-o']"
        _brandlist_list = ".inner > .fa"
        _brandlist_field = "#brandlist-step-browse"
        _brandlist_count_label = "//div[@class='inner']//a[@title='"+_brandlist+"']//span[@class='brandListCount']"

        self.page_obj = page
        self.brand_list_button = page.locator(_brandlist_button)

        self.brand_list_name_field = page.get_by_placeholder("Brand List Name")
        self.search_brand_field = page.locator(_brandlist_field).get_by_placeholder("Search...")
        self.brand_to_be_clicked = page.get_by_role("link")

        #Brand hierarchy
        self.viva_automotive_industry = page.get_by_role("link", name="VIVA")
        self.viva_automotive_cat = page.get_by_role("link", name="VIVA Automotive")
        self.viva_non_lux_sub_cat = page.get_by_role("link", name="VIVA Non-Luxury Auto")
        self.viva_honda_brand = page.get_by_role("link", name="Honda VIVA")
        self.save_brand_list_button = page.get_by_role("button", name="Save Brand List")

        #Brandlists
        self.viva_automated_test = page.get_by_text(_brandlist)
        self.viva_automated_test_edited = page.get_by_title(_brandlist_edit)

        #Brand counts
        self.expand_viva_automated_test = page.get_by_role("listitem").filter(has_text=_brandlist).locator("a").first
        self.viva_automated_test_brandlist_list = page.locator(_brandlist_list)
        self.viva_brandlist_count = page.locator(_brandlist_count_label)

        #delete and edit brandlist
        self.edit = page.get_by_role("listitem").filter(has_text=_brandlist).get_by_title("Edit")
        self.delete = page.get_by_role("listitem").filter(has_text=_brandlist_edit).get_by_title("Delete")
        self.delete_brandlist_page_delete_button     =   page.get_by_text("Delete", exact=True)

        #brandlists arrows
        self.select_all_button = page.get_by_title("Select All", exact=True).locator("i")
        self.deselect_all_button = page.get_by_title("Deselect All").locator("i")

        #brand only and all
        self.viva_automated_test_only = page.get_by_role("listitem").filter(has_text=_brandlist).locator("a").first

        self.click_on_only = page.get_by_role("link", name="only")
        self.click_on_all = page.get_by_role("link", name="all")

        #profile
        self.click_on_reset_ads = page.get_by_role("button", name="Reset Layout")
        self.select_profile_tiles = page.get_by_text("Select Profile Tiles")
        self.clear_selected_ads = page.get_by_role("button", name="Clear Ads")
        self.get_thumbnails = page.locator("label").filter(has_text="Thumbnails").locator("span").first

        #ad selection
        self.target_audience = page.locator("#add-panel").get_by_text("Target Audiences", exact=True)

        self.date_filter = page.locator("xpath=//a[@class='btn btn-block btn-fresh dropdown-toggle']")
        self.get_ad_list = page.get_by_title("(SP)")
        self.available_ads_date_filter = page.get_by_test_id("AdSelection_AvailableAds_dateFilter_select")


    def click_viva_automotive_industry(self):
        self.viva_automotive_industry.click()

    def click_viva_automotive_cat(self):
        self.viva_automotive_cat.first.click()

    def click_viva_non_lux_sub_cat(self):
        self.viva_non_lux_sub_cat.click()

    def click_create_brand_list(self):
        self.brand_list_button.click()

    def name_brand_list(self, brand_list_name):
        self.brand_list_name_field.fill(brand_list_name)

    def search_brand(self, brand):
        self.search_brand_field.fill(brand)

    def click_brand_searched(self, brand):
        self.brand_to_be_clicked.filter(has_text=brand).click()

    def clear_brand_search_field(self):
        self.search_brand_field.press("Meta+a")
        self.search_brand_field.fill("")

    def click_brand_right_arrow(self):
        self.brand_right_arrow.click()

    def click_save_brand_list_button(self):
        self.save_brand_list_button.click()

    def verify_brand_list_saved(self, brand_list_name):
        expect(self.page_obj.get_by_text(brand_list_name)).to_be_visible()

    def verify_brand_list_deleted(self, brand_list_name):
        expect(self.page_obj.get_by_role("listitem").filter(has_text=brand_list_name)).to_be_hidden()

    def click_clear_ads(self):
        self.clear_selected_ads.click()

    def click_select_all(self):
        self.select_all_button.first.click()

    def click_deselect_all(self):
        self.deselect_all_button.click()

    def click_edit_brandlist(self):
        self.viva_automated_test.hover()
        self.edit.click()

    def delete_brandlist(self):
        self.viva_automated_test_edited.hover()
        self.delete.click()
        self.delete_brandlist_page_delete_button.click()

    def verify_brandlist_count(self, count):
        self.expand_viva_automated_test.click()
        expect(self.viva_automated_test_brandlist_list).to_have_count(count)
        expect(self.viva_brandlist_count).to_have_text(str(count))

    def select_brandlist_only(self, count):
        self.viva_automated_test_brandlist_list.first.hover()
        self.click_on_only.click()
        expect(self.viva_brandlist_count).to_have_text(count)

    def select_brandlist_all(self, count):
        self.viva_automated_test_brandlist_list.first.hover()
        self.click_on_all.click()
        expect(self.viva_brandlist_count).to_have_text(count)

    #profile
    def select_default_profile(self):
        self.select_profile_tiles.click()
        self.click_on_reset_ads.click()

    def verify_tile_is_not_visable(self,tile):
        _locator = self.page_obj.locator("#detailPanelContent").get_by_text(tile)
        expect(_locator).not_to_be_visible()

    def verify_tile_is_visable(self,tile):
        _locator = self.page_obj.locator("#detailPanelContent").get_by_text(tile)
        expect(_locator).to_be_visible()

    def click_on_thumbnails(self):
        # self.select_profile_tiles.click()
        self.get_thumbnails.click()

    def click_target_audiences_tab(self):
        self.target_audience.click()

    def click_on_date_filter(self):
        self.date_filter.click()

    def change_date_filter(self, date):
        self.available_ads_date_filter.click()
        if date == 7:
            self.page_obj.get_by_role("link", name="7 Days").click()
        elif date == 14:
            self.page_obj.get_by_role("link", name="14 Days").click()
        elif date == 30:
            self.page_obj.get_by_role("link", name="30 Days").click()
        elif date == 60:
            self.page_obj.get_by_role("link", name="60 Days").click()
        elif date == 90:
            self.page_obj.get_by_role("link", name="90 Days").click()
        elif date == 180:
            self.page_obj.get_by_role("link", name="180 Days").click()
        elif date == 1:
            self.page_obj.get_by_role("link", name="1 Year").click()
        elif date == 3:
            self.page_obj.get_by_role("link", name="3 Year").click()
        elif date == 5:
            self.page_obj.get_by_role("link", name="5 Year").click()
        elif date == "All":
            self.page_obj.get_by_role("link", name="All").click()
        else:
            self.page_obj.get_by_role("link", name="7 Days").click()
        self.page_obj.wait_for_load_state("domcontentloaded")

    def click_on_first_ad(self):
        self.get_ad_list.first.click()
