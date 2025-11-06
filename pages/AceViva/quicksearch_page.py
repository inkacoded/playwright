from playwright.sync_api import expect


class QuickSearchVivaPage:

    def __init__(self, page):

        #Locators:
        _quicksearch_results = "//div[@id='quickSearchResultsWrapper']"
        _adList = "//div[@class='quickSearchResults']//div[@class='listAd item']"
        _12_months_only_checkbox = "//div[@id='quickSearchResultsWrapper']"

        self.page_obj = page

        #quicksearch
        self.first_quick_search_result_ad = page.locator("xpath=(//div[@class='listAd item'])[1]/div")
        self.quicksearch = page.get_by_test_id("QuickSearchWidget_search_input")
        self.quicksearch_results = page.locator(_quicksearch_results)
        self.quicksearch_results_clear_button = page.locator("//div[@id='quickSearchResultsWrapper']//button[@title='Close']")
        self.quicksearch_adList = page.locator(_adList)

        self.quicksearch_pid = page.get_by_text("Pid (...more results)")
        self.quicksearch_title = page.get_by_text("Title (...more results)")
        self.quicksearch_description = page.get_by_text("Description (...more results)")
        self.quicksearch_product = page.get_by_text("Product (...more results)")
        self.quicksearch_brand = page.get_by_text("Brand (...more results)")
        self.quicksearch_transcript = page.get_by_text("Transcript (...more results)")
        self.quicksearch_verbatim = page.get_by_text("Verbatim (...more results)")

        self.quicksearch_uncheck_pid = page.get_by_text("Pid", exact=True)
        self.quicksearch_uncheck_title = page.locator("#quickSearchResultsWrapper").get_by_text("Title")
        self.quicksearch_uncheck_product = page.locator("#quickSearchResultsWrapper").get_by_text("Product")
        self.quicksearch_uncheck_brand = page.locator("#quickSearchResultsWrapper").get_by_text("Brand")
        self.quicksearch_uncheck_description = page.locator("#quickSearchResultsWrapper").get_by_text("Description")

        self.show_past_12_months_only = page.locator("label").filter(has_text="Only show past 12 months").locator("i").first
        self.only_show_12_months_vis = page.locator("//i[@style='visibility: visible;']")

    #QuickSearch
    def send_data_to_quicksearch(self,input):
        self.quicksearch.fill(input)
        self.quicksearch.press("Enter")

    def click_on_first_quick_search_ad(self):
        self.first_quick_search_result_ad.click()

    def verify_quicksearch_results(self):
        expect(self.quicksearch_results).to_be_visible(timeout=10000)

    def clear_quicksearch_results(self):
        self.quicksearch_results_clear_button.first.click()
        expect(self.quicksearch_results_clear_button.first).to_be_hidden()

    def click_categories(self, category):
        if category == "pid":
            self.quicksearch_pid.click()
        elif category == "title":
            self.quicksearch_title.click()
        elif category == "brand":
            self.quicksearch_brand.click()
        elif category == "description":
            self.quicksearch_description.click()
        elif category == "product":
            self.quicksearch_product.click()

    def verify_pid_list(self,count):
        expect(self.quicksearch_adList).to_have_count(count)

    def uncheck_categories(self,category):
        if category == "pid":
            self.quicksearch_uncheck_pid.click()
        elif category == "title":
            self.quicksearch_uncheck_title.click()
        elif category == "brand":
            self.quicksearch_uncheck_brand.click()
        elif category == "description":
            self.quicksearch_uncheck_description.click()
        elif category == "product":
            self.quicksearch_uncheck_product.click()

    def verify_metadata(self,title,brand,product):
        _quicksearch_ad_title = self.page_obj.get_by_text(title, exact=True)
        _quicksearch_ad_brand = self.page_obj.get_by_text(brand, exact=True)
        _quicksearch_ad_product = self.page_obj.get_by_text(product, exact=True)

        expect(_quicksearch_ad_title).to_be_visible(timeout=10000)
        expect(_quicksearch_ad_brand.first).to_be_visible(timeout=10000)
        expect(_quicksearch_ad_product.first).to_be_visible(timeout=10000)

    def click_on_show_past_12_months_only(self):
        self.show_past_12_months_only.click()

    def verify_show_past_12_month_is_checked(self):
        expect(self.only_show_12_months_vis).to_be_visible(timeout=10000)

    def verify_product(self,product):
        _quicksearch_ad_product = self.page_obj.get_by_text(product, exact=True)
        expect(_quicksearch_ad_product.first).to_be_visible(timeout=10000)

    def verify_quicksearch_brand(self):
        expect(self.quicksearch_brand).to_be_visible()

    def verify_quicksearch_title(self):
        expect(self.quicksearch_title).to_be_visible()

    def verify_quicksearch_description(self):
        expect(self.quicksearch_description).to_be_visible()

    def verify_quicksearch_product(self):
        expect(self.quicksearch_product).to_be_visible()

    def verify_quicksearch_verbatim(self):
        expect(self.quicksearch_verbatim).to_be_visible()

    def verify_quicksearch_transcript(self):
        expect(self.quicksearch_transcript).to_be_visible()
