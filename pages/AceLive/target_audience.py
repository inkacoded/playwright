from playwright.sync_api import expect


class TargetAudience:

    def __init__(self, page):
        self.page_obj = page
        self.ta_menu = page.get_by_test_id("UpperNav_TargetAudiencePreview_open")
        self.ta_menu_title = page.locator(".preview-column-title > .fa")
        self.ta_tool = page.locator(".preview-column-title > .fa")
        self.ta_audience_manager_title = page.get_by_role("heading", name="Target Audience Manager")
        self.ta_audience_manager_text = page.get_by_text(
            "Use the Target Audience Manager to build custom scores and norms that will apply")
        self.create_new_button = page.get_by_test_id("TargetAudienceManager_createNew_select")
        self.ad_scope_text = page.get_by_text(
            "Ad Scope: What ads do you want to compare yours to? Please select some criteria ")
        self.ta_brand_hierarchy_option = page.get_by_role("link", name="Brand Hierarchy")

        self.ta_tag_option = page.get_by_role("link", name="Tag")
        self.ta_when_option = page.get_by_role("link", name="When")
        self.ta_adLength_option = page.get_by_role("link", name="Ad Length")
        # self.ta_page_option = page.get_by_role("link", name="Ad Length")
        self.ta_advanced_option = page.get_by_role("link", name="Advanced")

        self.hierarchy_column = page.get_by_role("link", name="Brand Hierarchy")

        self.hierarchy_list = page.locator(".treeContainer")

        self.automotive_hierarchy = page.locator("(//a[contains(text(),'Automotive')])[1]")
        self.luxury_auto_subhierarchy = page.locator("(//a[contains(text(),'Luxury Auto')])[1]")
        self.ad_item_button = page.get_by_title("Add Item").locator("i")
        self.select_sample_button = page.get_by_test_id("TargetAudienceManager_nav_sample_select")
        self.ad_sample_text = page.get_by_text(
            "Sample: Who do you want in the sample? Please select some criteria before saving")

        self.ta_community_settings_option = page.locator("//div[@class='community-settings']/div/ul/li")
        self.community_settings_count = 17

        self.review_n_save = page.get_by_test_id("TargetAudienceManager_nav_reviewAndSave")

        self.ta_name_field = page.get_by_test_id("TargetAudienceManager_taName_input")
        self.ta_name = "AutomationTA"

        self.save_n_apply = page.get_by_test_id("TargetAudienceManager_nav_saveAndApply")
        self.full_sample = page.locator("//div[@class='currentCommunity normFilterTrim' and contains(text(), 'Full Sample:')]")
        self.ta_active_field = page.locator("//div[@class='currentCommunity normFilterTrim']")
        self.ta_manager_name_in_menu = page.locator(f"//div[@class='community']//span[contains(text(), '{self.ta_name}')]")
        self.ta_delete_button = page.locator(f"//span[contains(text(), '{self.ta_name}')]/following-sibling::div//button[contains(@text,'Delete')]")
        self.ta_preview_button = page.locator(f"//span[contains(text(), '{self.ta_name}')]/following-sibling::div//button[contains(@text,'Preview')]")
        self.ta_delete_popup = page.locator(".discardOrDeleteMessage")
        self.ta_confirm_delete_button = page.get_by_role("button", name="Delete")
        self.ta_preview_menu_msg = page.get_by_text("Review your selections below before naming your Audience. You can go back and ed")
        self.ta_view_hiearchy = page.locator("//span[contains(text(), ' Luxury Auto (Category)')]")
        self.ta_view_when = page.locator("//span[contains(text(), '3 months')]")
        self.ta_view_intender_operator = page.locator("//span[contains(text(), 'OR')]")
        self.ta_view_close_button = page.locator("#communityManager").get_by_text("×")

    def click_ta_menu(self):
        self.ta_menu.click()
        expect(self.ta_menu_title).to_be_visible()

    def click_ta_tool(self):
        self.ta_tool.click()

    def verify_ta_menu_is_opened(self):
        expect(self.ta_audience_manager_title).to_be_visible()
        expect(self.ta_audience_manager_text).to_be_visible()

    def click_create_new_button(self):
        self.create_new_button.click()

    def verify_ta_ad_scope_title(self):
        expect(self.ad_scope_text).to_be_visible()

    def verify_ta_ad_scope_options(self):
        expect(self.ta_brand_hierarchy_option).to_be_visible()
        expect(self.ta_tag_option).to_be_visible()
        expect(self.ta_when_option).to_be_visible()
        expect(self.ta_advanced_option).to_be_visible()

    def verify_brand_hierarchy(self):
        expect(self.hierarchy_column).to_be_visible()

    def verify_ta_hierarchy_list(self):
        expect(self.hierarchy_list).to_be_visible()

    def select_hierarchy(self):
        self.automotive_hierarchy.click()
        self.luxury_auto_subhierarchy.click()

    def click_add_item(self):
        self.ad_item_button.click()

    def click_select_sample_button(self):
        self.select_sample_button.click()

    def verify_ta_manager_sample(self):
        expect(self.ad_sample_text).to_be_visible()

    def verify_ta_sample_list_count(self):
        expect(self.ta_community_settings_option).to_have_count(self.community_settings_count)

    def click_review_n_save(self):
        self.review_n_save.click()

    def enter_ta_name(self):
        self.ta_name_field.fill(self.ta_name)

    def click_save_n_apply(self):
        self.save_n_apply.click()

    def verify_ta_active(self):
        expect(self.ta_active_field).to_contain_text(self.ta_name)

    def delete_ta(self):
        self.ta_manager_name_in_menu.hover()
        self.ta_delete_button.click()
        expect(self.ta_delete_popup).to_be_visible()
        self.ta_confirm_delete_button.click()

    def click_ta_under_test_preview(self):
        self.ta_manager_name_in_menu.hover()
        self.ta_preview_button.click()

    def verify_preview_menu_msg(self):
        expect(self.ta_preview_menu_msg).to_be_visible()

    def verify_view_hierarchy(self):
        expect(self.ta_view_hiearchy).to_be_visible()
        expect(self.ta_view_when).to_be_visible()
        expect(self.ta_view_intender_operator).to_be_visible()

    def close_ta_view_menu(self):
        self.ta_view_close_button.click()





