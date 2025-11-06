from playwright.sync_api import expect


class AceLivePage:

    def __init__(self, page):
        self.page_obj = page
        self.create_brand_list_button = page.locator("css=i[class='fa fa-plus-square-o']")
        self.brand_list_name_field = page.get_by_placeholder("Brand List Name")
        self.search_brand_field = page.locator("#brandlist-step-browse").get_by_placeholder("Search...")
        self.brand_to_be_clicked = page.get_by_role("link")
        self.beverage_alcoholic_brand = page.get_by_role("link", name="Beverages - Alcoholic")
        self.liquor_sub_brand = page.get_by_role("link", name="Liquor")
        self.brand_right_arrow = page.get_by_title("Select All", exact=True).locator("i")
        self.brand_left_arrow = page.get_by_title("Deselect All", exact=True).locator("i")
        self.save_brand_list_button = page.get_by_role("button", name="Save Brand List")
        # self.brand_edit_btn = page.get_by_title("Edit", exact=True)

        # self.brand_delete_btn = page.get_by_title("Delete")
        self.delete_brand_prompt = page.get_by_text("Are you sure you want to delete")
        self.brand_delete_confirm_btn = page.get_by_text("Delete", exact=True)
        # self.brand_delete_confirm_btn = page.locator("//div[@id='deleteBrandlistConfirm']/div[3]/button[text("
        #                                              ")='Delete']")
        self.deleted_one_selected_brand = page.locator("(//div[@class='listContainer']//i[@class='fa fa-times'])[1]")
        self.quick_search_bar = page.get_by_test_id("QuickSearchWidget_search_input")
        self.only_show_12_months_vis = page.locator("//i[@style='visibility: visible;']")
        self.only_show_12_month_chkbx = page.locator("label").filter(has_text="Only show past 12 months").locator("i")

        # Quick Ad Search Locators

        self.quick_search_results_menu = page.locator("//div[@class='quickSearchResults']")
        self.quick_search_result_ad = page.locator("xpath=(//div[@class='listAd item'])[1]/div")
        self.active_item_ad = page.locator("//li[contains(@class,'activeItem')]")
        self.quick_ad_menu_title = page.get_by_text("title (...more results)")
        self.quick_ad_menu_verbatim = page.get_by_text("verbatim (...more results)")
        self.quick_ad_menu_description = page.get_by_text("description (...more results)")
        self.quick_ad_menu_product = page.get_by_text("product (...more results)")
        self.quick_ad_menu_brand = page.get_by_text("brand (...more results)")
        self.ad_selection_done_button = page.get_by_role("button", name="Done")
        self.quick_search_ad_title = page.locator(
            "xpath=(//div[@class='listAd item'])[1]//div[@class='info__left']/div[1]")
        self.quick_search_ad_brand = page.locator(
            "xpath=(//div[@class='listAd item'])[1]//div[@class='info__left']/div[2]")
        self.quick_search_ad_product = page.locator(
            "xpath=(//div[@class='listAd item'])[1]//div[@class='info__left']/div[3]")
        self.quick_search_ad_score = page.locator(
            "(//div[@class='listAd item'])[1]//div[@class='info__right']/div[1]")
        self.quick_search_ad_date = page.locator(
            "(//div[@class='listAd item'])[1]//div[@class='info__right']/div[2]")
        self.quick_search_ad_badges = page.locator("(//div[@class='listAd item'])[1]//div[@class='badges']/div")
        self.selected_ads_title = page.locator("//div[@class='brandAndTitle']/div[1]")
        self.selected_ads_brand = page.locator("//div[@class='brandAndTitle']/div[2]")
        # self.selected_ads_product = page.locator("//div[@class='column active']//div[@class='info__left']/div[3]")
        self.selected_ads_badges = page.locator("//div[@class='brandAndTitle']/div[3]/div")
        self.selected_ads_score = page.locator("//div[@class='scoreAndDate']/div[1]")
        self.selected_ads_date = page.locator("//div[@class='scoreAndDate']/div[2]")

        # Ad Selection Locators
        # self.target_audiences_tab = page.get_by_text("Target Audiences", exact=True)
        self.target_audiences_tab = page.get_by_test_id("AdSelection_TargetAudiencesList_expand")
        self.in_market_checkbox = page.get_by_test_id("AdSelection_AvailableAds_inMarket_checkbox")
        self.public_checkbox = page.locator(".selectionFilters > div:nth-child(2) > .fa")
        self.private_checkbox = page.locator(".selectionFilters--filter > .fa").first
        self.first_available_ad = page.locator("//ul[@id='list-ads-paginated']//li[1]")
        self.selected_ads = page.locator("#active-ads li")
        self.results_list = page.locator("#list-ads-paginated li")
        self.ad_selection_menu_open = page.locator("//div[@id='add-panel' and @class='panel-container open']")
        self.ad_option_dropdown_toggle = page.locator("//div[@class='controls__row']//button[@class='dropdown-toggle']")
        self.air_date_option = page.get_by_role("link", name="Air Date")
        self.score_option = page.get_by_role("link", name="Score")
        self.title_option = page.get_by_role("link", name="Title")
        self.length_option = page.get_by_role("link", name="Length")
        self.product_option = page.get_by_role("link", name="Product")
        self.ad_sort_toggle = page.locator("//div[@class='controls__row']//button[@class='direction']")
        self.available_ads_air_date_fields = page.locator("//ul[@id='list-ads-paginated']//div[@class='date']")
        self.available_ads_score_fields = page.locator("#list-ads-paginated .score")
        self.available_ads_count = page.locator("//div[@class='column available']//span[@class='title-count "
                                                "pull-right']")

        self.search_filter_menu = page.locator(".select2-results")
        self.available_ads_date_filter = page.get_by_test_id("AdSelection_AvailableAds_dateFilter_select")
        self.search_filter_ad_selection = page.get_by_placeholder("Search/Filter...")
        self.auto_tier_search_filter = page.get_by_text("Auto Tier")
        self.event_search_filter = page.locator("//strong[text()='Event']")
        self.family_search_filter = page.locator("//strong[text()='Family']")
        self.privateNormAccess_search_filter = page.get_by_text("PrivateNormAccess")
        self.source_search_filter = page.locator("//strong[text()='Source']")
        self.vehicleType_search_filter = page.get_by_text("Vehicle Type")
        self.auto_tier_1_filer = page.locator("//li[text()='Tier 1']")
        self.auto_tier_1_logo = page.locator("//li[@title='Tier 1']")
        self.too_many_ads_field = page.get_by_text("Too Many", exact=True)
        self.too_many_ads_warning = page.get_by_text("Your search has returned too many ads to display. Please "
                                                     "choose a shorter date r")

        # navigation column
        self.filters_text = page.locator("//div[@class='filters']")
        self.filters_dropdown = page.locator("//div[@class='widget']")
        self.filters_menu = page.locator("//div[@id='legendContent']/div[1]")
        self.filter_button = page.locator("(//div[@class='widget']//button)[1]")
        self.demographics_button = page.locator("//div[@class='widget']//div[text()='Demographics']")
        self.filter_gender_option = page.locator("//button[text()='Gender']")
        # self.filter_age_option = page.locator("//div[@class='widget']//div[text("
        #                                       ")='Demographics']/following-sibling::div/div[text()='Age']")
        self.filter_age_option = page.locator("//button[text()='Age']")
        self.filter_house_hold_option = page.locator("//button[text()='Household Income']")
        self.brand_view = page.locator("//button[@class='ToggleButtons-button']/span[text()='Brand']")
        self.ad_view = page.locator("//button[@class='ToggleButtons-button']/span[text()='Ad']")
        self.age18_35_checkbox = page.locator("//div[@data-testid='choice-checkbox-18to35']//input")
        self.age36_49_checkbox = page.locator("//div[@data-testid='choice-checkbox-36to49']//input")
        self.age50_plus_checkbox = page.locator("//div[@data-testid='choice-checkbox-50+']//input")
        self.male_checkbox = page.locator("//div[@data-testid='choice-checkbox-M']//input")
        self.female_checkbox = page.locator("//div[@data-testid='choice-checkbox-F']//input")
        self.under_40k_checkbox = page.locator("//div[@data-testid='choice-checkbox-under40k']//input")
        self.between_40_to_75k_checkbox = page.locator("//div[@data-testid='choice-checkbox-40kto75k']//input")
        self.over_75k_checkbox = page.locator("//div[@data-testid='choice-checkbox-over75k']//input")

        self.profile_tab_title = page.locator("//ul[@class='nav nav-tabs']/li[1]")

    def click_create_brand_list(self):
        self.create_brand_list_button.click()

    def name_brand_list(self, brand_list_name):
        self.brand_list_name_field.fill(brand_list_name)

    def clear_brand_list_name(self):
        self.brand_list_name_field.press("Meta+a")
        self.name_brand_list("")

    def search_brand(self, brand):
        self.search_brand_field.fill(brand)

    def click_brand_searched(self, brand):
        self.brand_to_be_clicked.filter(has_text=brand).click()

    def clear_brand_search_field(self):
        self.search_brand_field.press("Meta+a")
        self.search_brand_field.fill("")

    def click_beverage_alcoholic_industry(self):
        self.beverage_alcoholic_brand.click()

    def click_liquor_sub_brand(self):
        self.liquor_sub_brand.click()

    def click_brand_right_arrow(self):
        self.brand_right_arrow.click()

    def click_brand_left_arrow(self):
        self.brand_left_arrow.click()

    def click_save_brand_list_button(self):
        self.save_brand_list_button.click()

    def check_brand_list_saved(self, brand_list_name):
        expect(self.page_obj.get_by_text(brand_list_name)).to_be_visible()

    def click_brand_edit_btn(self, brand_name):
        self.page_obj.get_by_text(brand_name).hover()
        # self.brand_edit_btn.click()
        self.page_obj.get_by_role("listitem").filter(has_text=f"{brand_name}").get_by_title("Edit").click()

    def click_brand_delete_btn(self, brand_name):
        self.page_obj.get_by_text(brand_name).hover()
        # self.brand_delete_btn.click()
        self.page_obj.get_by_role("listitem").filter(has_text=f"{brand_name}").get_by_title("Delete").click()
        self.brand_delete_confirm_btn.click()

    def check_brand_list_deletion(self, brand_name):
        # expect(self.page_obj.get_by_text(brand_name)).to_be_hidden()
        expect(self.page_obj.get_by_role("listitem").filter(has_text=f"{brand_name}")).to_be_hidden()

    def remove_brand(self, num):
        for i in range(num):
            self.deleted_one_selected_brand.click()

    def send_data_quick_search(self, data):
        self.quick_search_bar.fill(data)
        self.quick_search_bar.press("Enter")

    def verify_show_past_12_month_is_checked(self):
        expect(self.only_show_12_months_vis).to_be_visible(timeout=20000)

    def click_12_month_box(self):
        self.only_show_12_month_chkbx.click()

    def verify_quick_search_result_appears(self):
        expect(self.quick_search_results_menu).to_be_visible(timeout=20000)

    def quick_ad_verify_title(self):
        expect(self.quick_ad_menu_title).to_be_visible()

    def quick_ad_verify_verbatim(self):
        expect(self.quick_ad_menu_verbatim).to_be_visible()

    def quick_ad_verify_description(self):
        expect(self.quick_ad_menu_description).to_be_visible()

    def quick_ad_verify_product(self):
        expect(self.quick_ad_menu_product).to_be_visible()

    def quick_ad_verify_brand(self):
        expect(self.quick_ad_menu_brand).to_be_visible()

    def click_quick_search_ad(self):
        self.quick_search_result_ad.click()

    def verify_ad_selected(self):
        expect(self.active_item_ad).to_be_visible(timeout=20000)

    def click_ad_selection_done(self):
        expect(self.ad_selection_menu_open).to_be_visible(timeout=20000)
        self.ad_selection_done_button.click()

    def get_quick_search_ad_title_text(self):
        return self.quick_search_ad_title.text_content()

    def get_quick_search_ad_brand_text(self):
        expect(self.quick_search_ad_brand).not_to_have_text("...")
        return self.quick_search_ad_brand.text_content()

    def get_quick_search_ad_product_text(self):
        return self.quick_search_ad_product.text_content()

    def get_quick_search_ad_score_text(self):
        return self.quick_search_ad_score.text_content()

    def get_quick_search_ad_date_text(self):
        return self.quick_search_ad_date.text_content()

    # def quick_search_ad_get_thumbnail(self):
    #     return self.quick_search_ad_thumbnail.get_attribute('style')

    def get_ad_badges(self, locator):
        badge_lst = []
        badges = locator.all()
        for badge in badges:
            badge_lst.append(badge.get_attribute('title'))
        return badge_lst

    def get_selected_ads_title_text(self):
        return self.selected_ads_title.text_content()

    def get_selected_ads_brand_text(self):
        return self.selected_ads_brand.text_content()

    # def get_selected_ads_product_text(self):
    #     return self.selected_ads_product.text_content()

    def get_selected_ads_score_text(self):
        return self.selected_ads_score.text_content()

    def get_selected_ads_date_text(self):
        return self.selected_ads_date.text_content()

    def verify_ad_data_matches(self, data):
        # print(data)
        expect(self.selected_ads_title).to_have_text(data['title'], timeout=20000)
        expect(self.selected_ads_brand).to_have_text(data['brand'], timeout=20000)
        # expect(self.get_selected_ads_product_text()).to_have_text(data['product'])
        expect(self.selected_ads_score).to_have_text(data['score'], timeout=20000)
        # date needs to be formatted to do check MM/DD/YY
        date_formatted = (data['date'])[0:5] + '/' + (data['date'])[8:]
        expect(self.selected_ads_date).to_have_text(date_formatted, timeout=20000)
        # print(f"Test selected badges {self.selected_ads_badges} and data set is {data['badges']}")
        expect(self.selected_ads_badges).to_have_count(len(set(data['badges'])), timeout=20000)

    def click_target_audiences_tab(self):
        self.target_audiences_tab.click()

    def click_in_market_checkbox(self):
        self.in_market_checkbox.click()

    def click_public_checkbox(self):
        self.public_checkbox.click()

    def click_private_checkbox(self):
        self.private_checkbox.click()

    def verify_result_list(self):
        self.page_obj.wait_for_load_state()
        expect(self.results_list).not_to_have_count(0, timeout=20000)

    def click_first_available_ad(self):
        self.first_available_ad.click()

    def click_air_date_option(self):
        self.ad_option_dropdown_toggle.click()
        self.air_date_option.click()

    def click_score_option(self):
        self.ad_option_dropdown_toggle.click()
        self.score_option.click()

    def click_title_option(self):
        self.ad_option_dropdown_toggle.click()
        self.title_option.click()

    def click_length_option(self):
        self.ad_option_dropdown_toggle.click()
        self.length_option.click()

    def click_product_option(self):
        self.ad_option_dropdown_toggle.click()
        self.product_option.click()

    def get_ad_selection_count(self):
        return self.available_ads_count.text_content()

    def click_sort_toggle(self):
        self.ad_sort_toggle.click()

    def get_sort_toggle_status(self):
        return self.ad_sort_toggle.get_attribute('title')

    def get_available_ads_air_date_fields(self):
        date_lst = []
        air_dates = self.available_ads_air_date_fields.all()
        for date in air_dates:
            date_lst.append(date.get_attribute('title'))
        return date_lst

    def get_available_ads_score_fields(self):
        score_lst = []
        scores = self.available_ads_score_fields.all()
        for score in scores:
            score_lst.append(score.text_content())
        return score_lst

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

    def click_search_filter_ad_selection(self):
        self.search_filter_ad_selection.click()

    def verify_search_filter_search_options(self):
        expect(self.auto_tier_search_filter).to_be_visible()
        expect(self.event_search_filter).to_be_visible()
        expect(self.family_search_filter).to_be_visible()
        expect(self.privateNormAccess_search_filter).to_be_visible()
        expect(self.source_search_filter).to_be_visible()
        expect(self.vehicleType_search_filter).to_be_visible()

    def search_filter_menu_is_open(self):
        if self.search_filter_menu.is_visible():
            return True
        return False

    def click_auto_tier_1_filter(self):
        self.auto_tier_1_filer.click()

    def verify_auto_tier_1_filter_selected(self):
        expect(self.auto_tier_1_logo).to_be_visible()

    def check_ad_selection_is_too_many(self):
        expect(self.too_many_ads_field).to_be_visible()

    def check_too_many_ads_warning(self):
        expect(self.too_many_ads_warning).to_be_visible()

    def get_ad(self, ad_uuid):
        expect(self.quick_search_results_menu).not_to_be_visible(timeout=20000)
        self.send_data_quick_search(ad_uuid)
        self.verify_quick_search_result_appears()
        self.click_quick_search_ad()
        self.click_ad_selection_done()

    def get_filter_state(self):
        class_attribute = self.filters_menu.get_attribute('class')
        if class_attribute == "row-fluid collapsed":
            # if closed then open it
            self.filters_text.click()
        expect(self.filters_dropdown).to_be_visible()

    def set_filter(self, slice_var, value):
        self.get_filter_state()
        expect(self.filter_button).to_be_visible(timeout=20000)
        self.filter_button.click()
        # expect(self.demographics_button).to_be_visible(timeout=20000)
        try:
            self.demographics_button.wait_for(state="visible", timeout=20000)
        except Exception as e:
            print(f"Demographics button not found, performing another click on filter button: {e}")
            self.filter_button.click()
        self.demographics_button.click()
        if slice_var.lower() == "gender":
            expect(self.filter_gender_option).to_be_visible(timeout=20000)
            self.filter_gender_option.hover()
            self.filter_gender_option.click()
        elif slice_var.lower() == "age":
            expect(self.filter_age_option).to_be_visible(timeout=20000)
            self.filter_age_option.hover()
            self.filter_age_option.click()
        elif slice_var.lower() == "hhi":
            expect(self.filter_house_hold_option).to_be_visible(timeout=20000)
            self.filter_house_hold_option.hover()
            self.filter_house_hold_option.click()
        else:
            raise Exception(f"Option '{slice_var}' not found")
        self.set_slicing_checkbox_state(slice_var, value)

    def click_brand_view(self):
        self.brand_view.click()

    def click_ad_view(self):
        self.ad_view.click()

    def set_slicing_checkbox_state(self, var, value):
        age_checkboxes = {"18": self.age18_35_checkbox, "36": self.age36_49_checkbox, "50": self.age50_plus_checkbox}
        gender_checkboxes = {"male": self.male_checkbox, "female": self.female_checkbox}
        hhi_checkboxes = {"40k": self.under_40k_checkbox, "40-75k": self.between_40_to_75k_checkbox,
                          "75k": self.over_75k_checkbox}
        if var.lower() == "gender":
            test_list = gender_checkboxes
        elif var.lower() == "age":
            test_list = age_checkboxes
        elif var.lower() == "hhi":
            test_list = hhi_checkboxes
        else:
            raise Exception(f"Option '{var}' not found")
        result = test_list[value].is_checked()
        if not result:
            # If the checkbox is not checked, hover and click it
            test_list[value].click(force=True)
        for item in test_list:
            # Check the state of each checkbox
            result = test_list[item].is_checked()
            if value == item:
                continue
            if result:
                test_list[value].wait_for(state="visible", timeout=20000)
                test_list[item].click(force=True)

    def get_tab_state(self, tab_class_locator):
        class_attribute = tab_class_locator.get_attribute('class')
        if "active" in class_attribute:
            return True
        else:
            return False

    def click_profile_tab(self):
        self.profile_tab_title.click()
        expect(self.profile_tab_title).to_have_class("active", timeout=20000)

    def verify_selected_ads_count(self, num):
        expect(self.selected_ads).to_have_count(num, timeout=20000)