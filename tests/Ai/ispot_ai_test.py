from pages.AceLive.acelive_page import AceLivePage
from pages.Navigation.navigation_bar import NavigationPage
from pages.Ai.ispot_ai import AiPage
import pytest


# DEBUG=pw:api pytest -s tests/AceLive/adQuickSearch_test.py --headed --slowmo=300

@pytest.mark.usefixtures("one_time_set_up")
class TestIspotAi:

    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up):
        self.page = one_time_set_up
        self.alp = AceLivePage(page=self.page)
        self.nav = NavigationPage(page=self.page)
        self.ai = AiPage(page=self.page)

    def test_message_box(self):
        self.ai.verify_message_box()
