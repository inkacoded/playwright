from playwright.sync_api import expect


class NavigationPage:
    def __init__(self, page):
        self.user_options = page.locator("#upperNav div").filter(has_text="Breaking Ads").get_by_role("button").nth(3)
        self.logout_option = page.get_by_role("link", name="Logout")
        self.ad_quick_search_field = page.get_by_placeholder("Search...")
        self.show_past_12_months_checkbox = page.locator("label").filter(has_text="Only show past 12 months")
        self.past_12_months_checked = page.locator("xpath=//i[@style='visibility: visible;']")
        self.quick_search_ads = page.locator("xpath=//div[@class='listAd item']")
        self.lob_menu = page.locator("#js-react-primary-menu").get_by_role("button")
        self.ace_lob = page.get_by_role("link", name="Ace LIVE")
        self.viva_lob = page.get_by_role("link", name="Ace VIVA")
        self.media_measurement = page.get_by_test_id("PrimaryMenu_mediaMeasurement_link")

        self.ad_selection_done = page.get_by_role("button", name="Done")
        self.information_menu = page.get_by_test_id("UpperNav_InformationMenu_open")
        self.information_ace_emo_ref = page.get_by_role("button", name="Ace Emo Reference")

        self.first_active_ad = page.locator("//div[@data-bind='text: $data.uuid'][1]")
        self.second_active_ad = page.locator("//div[@data-bind='text: $data.uuid'][2]")
        self.last_active_ad = page.locator("//div[@data-bind='text: $data.uuid'][40]")
        self.clear_ads = page.get_by_role("button", name="Clear Ads")
        self.active_ad_list_button = page.locator("//button[@class='addPannelToggle']")
        self.ad_list_menu = page.locator("//div[@id='uuidPidList']")

    def logout(self):
        self.click_user_options()
        self.click_logout()

    def check_user_options(self):
        expect(self.user_options).to_be_visible()

    def click_user_options(self):
        self.user_options.is_visible()
        self.user_options.click()

    def click_logout(self):
        self.logout_option.is_visible()
        self.logout_option.click()

    def click_12_month_checkbox(self):
        self.show_past_12_months_checkbox.click()

    def check_12_month_check_is_clicked(self):
        expect(self.show_past_12_months_checkbox).to_be_visible()

    def click_lob_menu(self):
        self.lob_menu.click()

    def goto_live_lob(self):
        self.click_lob_menu()
        self.ace_lob.click()

    def goto_viva_lob(self):
        self.click_lob_menu()
        self.viva_lob.click()

    def goto_media_measurement(self):
        self.click_lob_menu()
        self.media_measurement.click()

    def click_on_adselection_done(self):
        self.ad_selection_done.click()

    def click_information_menu(self):
        self.information_menu.click()

    def click_ace_emo_ref(self):
        self.information_ace_emo_ref.is_visible()
        self.information_ace_emo_ref.click()

    def get_first_active_ad_uuid(self):
        _locator = self.first_active_ad
        return _locator.text_content()

    def get_2nd_active_ad_uuid(self):
        _locator = self.second_active_ad
        return _locator.text_content()

    def get_last_active_ad_uuid(self):
        _locator = self.last_active_ad
        return _locator.text_content()

    def click_on_clear_ads_button(self):
        self.clear_ads.click()

    def click_active_ad_list_button(self):
        self.active_ad_list_button.click(modifiers=["Alt"])

    def clear_esc_active_ad_list(self):
        self.ad_list_menu.press("Escape")
