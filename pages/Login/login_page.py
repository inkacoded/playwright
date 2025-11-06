from pages.Navigation.navigation_bar import NavigationPage
from pages.Ai.ispot_ai import AiPage
from playwright.sync_api import Playwright, sync_playwright, expect
import time


class LoginPage:
    def __init__(self, page):
        self.page = page
        self.nav = NavigationPage(self.page)
        self.ai = AiPage(self.page)
        self.email_address_field = page.get_by_placeholder("Email Address")
        self.continue_button = page.get_by_role("button", name="Continue")
        self.password_field = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.invalid_email_text = page.get_by_text("Please enter a valid email address")
        self.login_fail_text = page.get_by_text("Login failed")
        self.done_button = page.get_by_role("contentinfo").get_by_role("button", name="Done")
        self.ad_present = page.locator(".legendBrandList")
        self.ad_selection_menu_open = page.locator("//div[@id='add-panel' and @class='panel-container open']")
        self.ad_list = page.locator("//div[@class='activeItemDiv']/ul")
        # self.ad_selection_menu = page.get_by_text("Ad Selection Done")
        self.ad_selection_menu = page.locator("//div[@class='title']/div/span[2][text()='Selection']")
        self.remove_ad = page.get_by_role("listitem").get_by_title("Remove").first
        self.x_locator_ad = page.locator("(//a[@title='Remove']/i)[1]")
        self.live_page = page.get_by_title("iSpot.tv - Ace LIVE")
        self.viva_page = page.get_by_title("iSpot.tv - Ace VIVA")
        self.im_pop_up = page.get_by_text("Introducing Ace In-MarketAce In-Market measures the "
                                          "impact of a viewer's perceiv")
        self.clear_ads_button = page.get_by_role("button", name="Clear Ads")
        self.logo = page.locator(".aceLogo")

    def login(self, email, password):
        self.enter_email(email)
        self.click_continue_btn()
        self.enter_password(password)
        self.click_login_button()
        # print(">>>LOGGED IN<<<<")

    def clear_email_field(self):
        self.email_address_field.clear()
        self.email_address_field.fill("")
        self.click_continue_btn()

    def enter_email(self, username):
        self.email_address_field.fill(username)

    def enter_password(self, password):
        self.password_field.fill(password)

    def click_continue_btn(self):
        self.continue_button.click()

    def verify_bad_email(self):
        expect(self.invalid_email_text).to_be_visible()

    def verify_login_failed(self):
        expect(self.login_fail_text).to_be_visible()

    def clear_password_field(self):
        self.password_field.clear()

    def click_login_button(self):
        self.login_button.click()

    def verify_login_successful(self):
        self.nav.check_user_options()

    def click_done_button(self):
        self.done_button.click()

    def delete_ads(self):
        expect(self.ad_list).to_be_visible(timeout=20000)
        # ads = self.ad_present.count()
        # for x in range(ads):
        #     self.x_locator_ad.hover()
        #     self.x_locator_ad.click()
        self.clear_ads_button.click()
        expect(self.ad_selection_menu_open).to_be_visible(timeout=20000)

    # Wait until the page title stops changing
    def wait_until_title_stable(self, timeout=50000, interval=1000):

        previous_title = None
        stable_title = None
        elapsed_time = 0

        while elapsed_time < timeout:
            self.page.wait_for_load_state("load")
            current_title = self.page.title()
            if current_title == previous_title:
                stable_title = current_title
                break
            previous_title = current_title
            self.page.wait_for_timeout(interval)
            elapsed_time += interval

        if stable_title is None:
            raise TimeoutError("Page title did not stabilize within the timeout period.")
        return stable_title

    def check_page_state(self, lob):
        # try:
        #     self.im_pop_up.wait_for()
        # except:
        #     print("IM Pop up not found")
        # finally:
        #     if self.im_pop_up.is_visible():
        #         # print("Found pop up")
        #         self.click_done_button()
        # self.page.wait_for_function("() => document.title !== 'Login | iSpot.tv'")
        self.page.wait_for_load_state("load")
        self.logo.wait_for(timeout=20000)
        # ''' Use the ad list as an anchor, so the page.title have enough time to load and update to ispot viva if the
        # user is cached on Ace Viva'''
        # expect(self.ad_list).to_be_visible(timeout=20000)
        # Example usage

        if "AceLive" in lob:
            stable_title = self.wait_until_title_stable()
            # print(f"Stable page title: {stable_title}")
            # self.page.wait_for_url("https://live.acemetrix.com/html/")
            # expect(self.page).not_to_have_title("Login | iSpot.tv", timeout=120000)
            # start_time = time.time()
            # while title == "Login | iSpot.tv":
            #     time.sleep(1)
            #     now = time.time()
            #     time_taken = now - start_time
            #     print(f">>>Time Taken {time_taken}<<<")
            #     title = self.page.title()
            #     if time_taken > 60:
            #         break
            # print(f">>>After waiting title is: {title} <<<")
            page_title = self.page.title()
            # print("**** Page Title is: ", page_title, " ****")
            if page_title == "iSpot.tv - Ace LIVE":
                result = self.ad_selection_menu.count()
                if result < 1:
                    # result = expect(self.ad_selection_menu).not_to_be_visible()
                    # if expect(self.ad_selection_menu).not_to_be_visible():
                    #    print("HERE IF AD SELECTION IS NOT VISIBLE")
                    self.delete_ads()
                expect(self.ad_selection_menu).to_be_visible(timeout=20000)
            else:
                self.nav.goto_live_lob()
                self.check_page_state("AceLive")
        elif "AceViva" in lob:
            stable_title = self.wait_until_title_stable()
            # print(f"Stable page title: {stable_title}")
            if self.page.title() == "iSpot.tv - Ace VIVA":
                # print("inside viva page")
                if self.ad_selection_menu.count() < 1:
                    self.delete_ads()
                expect(self.ad_selection_menu).to_be_visible()
            else:
                # print("viva page verification not found")
                self.nav.goto_viva_lob()
                self.check_page_state("AceViva")
        elif "Ai" in lob:
            stable_title = self.wait_until_title_stable()
            # print(f"Stable page title: {stable_title}")
            if self.page.title() == "iSpot AI | iSpot.tv":
                expect(self.ai.message_input).to_be_visible()
            else:
                retries = 1
                max_retries = 10
                while retries <= max_retries:
                    try:
                        self.page.goto("https://ai.ispot.tv/")
                    except:
                        time.sleep(2)
                        # print(f"Failed Retries {retries}")
                        retries += 1
                        continue
                    break
                self.check_page_state("Ai")



