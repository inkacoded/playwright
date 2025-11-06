from pages.AceLive.acelive_page import AceLivePage
from pages.Login.login_page import LoginPage
from pages.Navigation.navigation_bar import NavigationPage
from pages.AceLive.profile import AceLiveProfile
import pytest


# py.test -s -v tests/AceLive/profile_test.py

@pytest.mark.usefixtures("one_time_set_up")
class TestProfile:

    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up, yaml_config):
        self.page = one_time_set_up
        self.alp = AceLivePage(page=self.page)
        self.lp = LoginPage(page=self.page)
        self.np = NavigationPage(page=self.page)
        self.al_profile = AceLiveProfile(page=self.page)
        self.test_data = yaml_config("profile.yaml")

    @pytest.mark.smoke
    @pytest.mark.dependency(name="profile_tab_ok")
    @pytest.mark.test_key("CTC-72")
    def test_profile_tab(self):
        is_active = self.alp.get_tab_state(self.alp.profile_tab_title)
        if is_active == False:
            self.alp.click_profile_tab()
        self.alp.get_ad(self.test_data["ACELIVE"]["TEST_AD"])
        self.al_profile.verify_profile_tab_active()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["profile_tab_ok"], name="play_video_ok")
    @pytest.mark.test_key("CTC-74")
    def test_play_video(self):
        self.al_profile.click_button_video()
        # self.al_profile.click_play_video()
        self.al_profile.check_video_plays()
        self.al_profile.click_close_video_button()


    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["play_video_ok"], name="profile_tile_ok")
    @pytest.mark.test_key("CTC-4533")
    def test_profile_tile(self):
        self.al_profile.verify_profile_tile_collapsed()
        self.al_profile.click_profile_tiles()
        self.al_profile.verify_profile_tile_opened()
        self.al_profile.verify_profile_tiles_count()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["profile_tile_ok"], name="empty_profile_tile_ok")
    @pytest.mark.test_key("CTC-4534")
    def test_profile_tile_empty(self):
        self.al_profile.remove_all_profile_tiles()
        self.al_profile.verify_empty_profile_message()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["empty_profile_tile_ok"], name="scores_tile_ok")
    @pytest.mark.test_key("CTC-4494")
    def test_score_tile(self):
        self.al_profile.click_profile_tile_with_name("Scores")
        self.al_profile.verify_profile_tile_information("Scores")
        self.al_profile.verify_score_card_tile_data()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["scores_tile_ok"], name="demographics_tile_ok")
    @pytest.mark.test_key("CTC-4495")
    def test_ace_emo_tile(self):
        self.al_profile.click_profile_tile_with_name("Ace Emo")
        self.al_profile.verify_profile_tile_information("Emos")
        self.al_profile.verify_emos_card_tile_data()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["demographics_tile_ok"], name="viewers_voice_tile_ok")
    @pytest.mark.test_key("CTC-4496")
    def test_viewers_voice_tile(self):
        self.al_profile.click_profile_tile_with_name("Viewer's Voice")
        self.al_profile.verify_profile_tile_information("Viewer's Voice")
        self.al_profile.verify_viewers_voice_card_tile_data()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["viewers_voice_tile_ok"], name="brand_recognition_tile_ok")
    @pytest.mark.test_key("CTC-4497")
    def test_brand_recognition_tile(self):
        self.al_profile.click_profile_tile_with_name("Brand Recognition")
        self.al_profile.verify_profile_tile_information("Brand Recognition")
        self.al_profile.verify_brand_recognition_card_tile_data()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["brand_recognition_tile_ok"], name="representative_verbatims_tile_ok")
    @pytest.mark.test_key("CTC-4498")
    def test_represenative_verbatims_tile(self):
        self.al_profile.click_profile_tile_with_name("Representative Verbatims")
        self.al_profile.verify_profile_tile_information("Representative Verbatims")
        self.al_profile.verify_represenative_verbatims_card_tile_data()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["representative_verbatims_tile_ok"], name="single_best_thing_title_ok")
    @pytest.mark.test_key("CTC-4499")
    def test_single_best_thing_title(self):
        self.al_profile.click_profile_tile_with_name("Single Best Thing")
        self.al_profile.verify_profile_tile_information("Single Best Thing")
        self.al_profile.verify_single_best_thing_card_tile_data()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["single_best_thing_title_ok"], name="polariry_tile_ok")
    @pytest.mark.test_key("CTC-4500")
    def test_polarity(self):
        self.al_profile.click_profile_tile_with_name("Polarity")
        self.al_profile.verify_profile_tile_information("Polarity")
        self.al_profile.verify_polarity_tile_data()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["polariry_tile_ok"], name="details_tile_ok")
    @pytest.mark.test_key("CTC-4501")
    def test_details(self):
        self.al_profile.click_profile_tile_with_name("Details")
        self.al_profile.verify_profile_tile_information("Details")
        self.al_profile.verify_details_tile_data()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["details_tile_ok"], name="trace_ok")
    @pytest.mark.test_key("CTC-4502")
    def test_trace(self):
        self.al_profile.click_profile_tile_with_name("Trace Chart")
        self.al_profile.verify_profile_tile_information("Trace")
        self.al_profile.verify_trace_data()
        # self.al_profile.verify_trace_slicing()
        self.al_profile.verify_trace_data()

    @pytest.mark.smoke
    @pytest.mark.dependency(depends=["trace_ok"], name="score_chart_ok")
    @pytest.mark.test_key("CTC-4503")
    def test_score_chart(self):
        self.al_profile.click_profile_tile_with_name("Score Chart")
        self.al_profile.verify_score_chart_tile()
        self.al_profile.verify_score_chart_data()
        # self.al_profile.verify_score_chart_slicing()
        self.al_profile.verify_score_chart_data()
