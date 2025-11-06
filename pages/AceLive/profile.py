from playwright.sync_api import expect
import re
import os
from dotenv import load_dotenv

DOTENV_PATH = os.path.join(os.getcwd(), 'configfiles', '.env')
load_dotenv(DOTENV_PATH)



class AceLiveProfile:

    def __init__(self, page):
        self.info_tile = None
        self.check_box_tile = None
        self.check_box_locator = None
        self.dummy_tile_name_locator = None
        self.page_obj = page
        self.profile_tab = page.locator("//li[@class='profile active']/a/span[text()='Profile']")
        self.profile_tile_collapse = page.locator("//div[@class='row-fluid collapsed']")
        self.profile_tile_section = page.locator("//div[@class='tilePreferencesWrapper']")
        self.profile_tile_open = page.locator("//div[@class='row-fluid']/div[@class='tilePreferencesWrapper']")
        self.profile_tiles_count = page.locator("//div[@class='tilePreferences']/label")
        self.profile_tile_check_buttons = page.locator("//div[@class='tilePreferences']/label/span/i")
        self.empty_profile_message = page.get_by_text('Please select at least one item from "PROFILE TILES" on the '
                                                      'left.')
        self.tool_tip_shown = page.locator("//div[@role='tooltip']")
        self.emos_chart = page.locator("//div[@class='fingerprintChartContainer']")
        self.top_3_emos = page.locator("//div[@class='segmentTileBar']")
        self.top_emos = page.locator("//p[text()='Top Emos']")
        self.viewers_voice_chart = page.locator("//div[@class='verbatimWordCloud']")
        self.rep_verbatims = page.locator(".topVerbatim")
        self.rep_3_verbatims = page.locator("//div[@class='topVerbatim']/div")
        self.single_best_thing_segments = page.locator("//div[@class='segmentBars PERCENT']/div")
        self.polarity_image = page.locator("div[class='polarityChart'] div svg")
        self.polarity_no_data_image = page.locator("//div[@class='polarityChart']/div[@class='no-data-msg']")
        self.details_container = page.locator("//div[@class='thumbsContainer']")
        self.play_button = page.locator("(//button[@class='playBtn'])[1]")
        self.play_video = page.get_by_role("button", name="Play Video")
        self.video_playing_locator = page.locator("//div[contains(@class, 'vjs-playing')]")
        self.video_error_locator = page.get_by_text("The media could not be loaded")
        self.close_video_button = page.locator("//div[@id='modalVideo']/div/button")
        self.trace_canvas = page.locator("//div[@class='segment-chart']/div/div/canvas")
        self.trace_chart = page.locator("//div[@class='segment-chart']/div[@class='chartContainer']")
        self.trace_slicing_button = page.locator("//span[@class='tileTitle__text' and text()='Trace']/following-sibling::div/button")
        self.trace_slice_dropdown = page.locator("//span[@class='tileTitle__text' and text()='Trace']/following-sibling::div/ul/li")
        self.trace_slicing_overall = page.locator("//span[@class='tileTitle__text' and text()='Trace']/following-sibling::div/ul/li/a[text()='Overall']")
        self.score_chart_titles = page.locator("(//div[@class='scoreNorm hasPercentile'])[2]")
        self.score_chart_data = page.locator("(//div[@class='scoreNorm hasPercentile'])[2]/following-sibling::div")
        self.score_chart_button = page.locator("(//div[@class='scoreNorm hasPercentile'])[2]/preceding-sibling::div[1]/div/button")
        self.score_chart_dropdown = page.locator("(//div[@class='scoreNorm hasPercentile'])[2]/preceding-sibling::div[1]/div/ul/li")
        self.score_chart_slicing_overall = page.locator(
            "(//div[@class='scoreNorm hasPercentile'])[2]/preceding-sibling::div[1]/div/ul/li/a[text()='Components']")

    def verify_profile_tab_active(self):
        expect(self.profile_tab).to_be_visible()

    def verify_profile_tile_collapsed(self):
        expect(self.profile_tile_collapse).to_be_visible()

    def click_profile_tiles(self):
        self.profile_tile_section.click()

    def verify_profile_tile_opened(self):
        expect(self.profile_tile_open).to_be_visible()

    def get_select_profiles_count(self):
        count = self.profile_tiles_count.count()
        return count

    def verify_profile_tiles_count(self):
        count = self.get_select_profiles_count()
        expect(self.profile_tiles_count).to_have_count(count)

    def click_profile_tile_with_name(self, tile_name):
        profile_tile_name = f"//label[@class='checkbox']/span[text()=\"{tile_name}\"]"
        self.dummy_tile_name_locator = self.page_obj.locator(profile_tile_name)
        self.dummy_tile_name_locator.click()

    def remove_all_profile_tiles(self):
        count = self.get_select_profiles_count()
        counter = 0
        for i in range(count):
            counter += 1
            checkbox_locator = f"(//div[@class='tilePreferences']/label/span/i)[{counter}]"
            self.check_box_locator = self.page_obj.locator(checkbox_locator)
            result = self.check_box_locator.get_attribute('class')
            if "check" in result:
                text_locator_for_checkbox = "/parent::span/following-sibling::span"
                self.check_box_locator = self.page_obj.locator(checkbox_locator + text_locator_for_checkbox)
                checkbox_name = self.check_box_locator.text_content()
                self.click_profile_tile_with_name(checkbox_name)

    def verify_empty_profile_message(self):
        expect(self.empty_profile_message).to_be_visible()

    def verify_profile_tile_information(self, tile_name):
        selector = f"//span[@class='tileTitle__text' and text()=\"{tile_name}\"]"
        self.info_tile = self.page_obj.locator(selector)
        self.info_tile.hover()
        selector = f"//span[@class='tileTitle__text' and text()=\"{tile_name}\"]/following-sibling::div/i"
        self.info_tile = self.page_obj.locator(selector)
        self.info_tile.scroll_into_view_if_needed()
        self.info_tile.hover()
        expect(self.info_tile).to_be_visible()
        self.info_tile.click()
        expect(self.tool_tip_shown).to_be_visible()

    def verify_score_card_tile_data(self):
        values = ["Ace Score", "Attention", "Likeability", "Watchability", "Information", "Change", "Desire",
                  "Relevance"]
        counter = 0
        for value in values:
            counter += 1
            locator = f"//span[@class='labels']/span[text()='{value}']"
            self.dummy_tile_name_locator = self.page_obj.locator(locator)
            expect(self.dummy_tile_name_locator).to_be_visible()
            score_locator = f"(//div[@class='values']//strong[@class='score'])[{counter}]"
            score = self.page_obj.locator(score_locator).text_content()
            assert score.isdigit()

    def verify_emos_card_tile_data(self):
        expect(self.emos_chart).to_be_visible(timeout=60000)
        expect(self.top_emos).to_be_visible()
        expect(self.top_3_emos).to_have_count(3)

    def verify_viewers_voice_card_tile_data(self):
        expect(self.viewers_voice_chart).to_be_visible()

    def verify_brand_recognition_card_tile_data(self):
        options = ["Total Match", "Brand Match", "Product Match", "Went By Too Fast", "Don't Remember", "Didn't "
                                                                                                        "Recognize "
                                                                                                        "Name/Logo",
                   "Non Matches"]
        for option in options:
            locator = f"//span[text() =\"{option}\"]"
            self.dummy_tile_name_locator = self.page_obj.locator(locator)
            expect(self.dummy_tile_name_locator).to_be_visible()

    def verify_represenative_verbatims_card_tile_data(self):
        expect(self.rep_verbatims).to_be_visible()
        expect(self.rep_3_verbatims).to_have_count(3)

    def verify_single_best_thing_card_tile_data(self):
        expect(self.single_best_thing_segments).to_have_count(8)
        for num in range(8):
            locator_score = f"//div[@class='segmentBars PERCENT']/div[{num + 1}]/span[@class='scores']/span[1]"
            locator_norm = f"//div[@class='segmentBars PERCENT']/div[{num + 1}]/span[@class='scores']/span[2]"
            self.dummy_tile_name_locator = self.page_obj.locator(locator_score)
            expect(self.dummy_tile_name_locator).to_be_visible()
            self.dummy_tile_name_locator = self.page_obj.locator(locator_norm)
            expect(self.dummy_tile_name_locator).to_be_visible()

    def verify_polarity_tile_data(self):
        expect(self.polarity_image.or_(self.polarity_no_data_image)).to_be_visible()

    def click_button_video(self):
        self.play_button.click()

    def click_play_video(self):
        self.play_video.click()

    def check_video_plays(self):
        if os.getenv('TEST_ENV') != 'prod':
            expect(self.video_playing_locator.or_(self.video_error_locator)).to_be_visible()
        else:
            expect(self.video_playing_locator).to_be_visible()

    def click_close_video_button(self):
        self.close_video_button.click()

    def verify_details_tile_data(self):
        expect(self.details_container).to_be_visible()

    def verify_trace_data(self):
        expect(self.trace_canvas).to_be_visible()
        expect(self.trace_chart).to_be_visible()

    def verify_trace_slicing(self):
        self.trace_slicing_button.click()
        expect(self.trace_slice_dropdown).to_have_count(9)
        self.trace_slicing_overall.click()

    def verify_score_chart_tile(self):
        expect(self.score_chart_titles).to_be_visible()

    def verify_score_chart_data(self):
        expect(self.score_chart_data).to_be_visible()

    def verify_score_chart_slicing(self):
        self.score_chart_button.click()
        self.score_chart_button.click()
        expect(self.score_chart_dropdown).to_have_count(9)
        self.score_chart_slicing_overall.click()


