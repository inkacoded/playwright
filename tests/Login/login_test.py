import pytest
from pages.Login.login_page import LoginPage
from pages.Navigation.navigation_bar import NavigationPage
import os


# from pytest_testrail.plugin import pytestrail

# py.test -s -v tests/Login/login_test.py

@pytest.mark.usefixtures("one_time_set_up")
class TestLogin:

    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up, config):
        self.page = one_time_set_up
        self.lp = LoginPage(page=self.page)
        self.nav = NavigationPage(page=self.page)
        self.cfg = config
        self.email = os.getenv('EMAIL')
        self.password = os.getenv('EMAIL_PASSWORD')

    @pytest.mark.regression
    @pytest.mark.test_key("CTC-4460")
    def test_invalid_email(self):
        self.page.wait_for_load_state()
        if self.lp.im_pop_up.is_visible():
            print("Found pop up")
            self.lp.click_done_button()
        self.nav.logout()
        self.lp.clear_email_field()
        self.lp.enter_email("")
        self.lp.click_continue_btn()
        self.lp.verify_bad_email()

    @pytest.mark.regression
    @pytest.mark.test_key("CTC-35")
    def test_invalid_login(self):
        self.lp.login(self.email, self.cfg["EMAILS"]["invalidPassword"])
        self.lp.verify_login_failed()

    @pytest.mark.regression
    @pytest.mark.test_key("CTC-32")
    def test_valid_login(self):
        self.lp.clear_password_field()
        self.lp.enter_password(self.password)
        self.lp.click_login_button()
