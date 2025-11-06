from pages.AceViva.aceviva_page import AceVivaPage
from pages.Navigation.navigation_bar import NavigationPage
from pages.AceViva.quicksearch_page import QuickSearchVivaPage
import pytest

# py.test -s -v tests/AceViva/profile_viva_test.py
# py.test -s -v  --headed tests/AceViva/profile_viva_test.py

'''Test Scenarios Covered:
1. Verify default profile tiles - done
2. Activate new tiles - done
3. Deactivate a tile - done
    page.get_by_title("Brand: Denny's VIVA").locator("div").click()
    
    ad search = 227f4f2e-0a95-47bf-af03-9c05da48fe99
    page.get_by_role("article").filter(has_text="View All Brand Recognition").get_by_role("button", name="").click()


'''


@pytest.mark.usefixtures("one_time_set_up")
class TestProfileViva:

    @pytest.fixture(autouse=True)
    def class_setup(self, one_time_set_up):
        self.page = one_time_set_up
        self.avp = AceVivaPage(page=self.page)
        self.nav = NavigationPage(page=self.page)
        self.qsp = QuickSearchVivaPage(page=self.page)
    '''
        Default profiles:
            Scores
            Viewer Voice
            Verbatims
            Brand Recogniton
            Single Best Thing
            Details
            Trace Overall
            Thumbnails
            Notes (admin users?)
    '''

    def test_default_profile(self):
        # tiles
        _score_text = "Scores"
        _viewer_scores_text = "Viewer's Voice"
        _brand_rec_text = "Brand Recogniton"
        _verbatims_text = "Representative Verbatims"
        _single_best_thing_text = "Single Best Thing"
        _polarity_text = "Polarity"

        _details_text = "Details"
        _trace_text = "Trace Overall"
        _thumbnails_text = "Thumbnails"
        _emo_text = "Emo"
        _notes_text = "Notes"


        self.qsp.send_data_to_quicksearch("bbb3fc78-dfb6-4e39-9667-888dda84e75c")
        self.page.get_by_text("(SP) Network Soccer").click()


        # self.avp.click_on_target_audience()
        # self.avp.click_on_date_filter()
        # self.avp.click_on_1yr_date_filter()
        # self.avp.click_on_first_ad()
        self.nav.click_on_adselection_done()

        # start of default profile test, check the default tiles are visible

        self.avp.select_default_profile()
        self.avp.verify_tile_is_visable(_score_text)
        self.avp.verify_tile_is_visable(_verbatims_text)
        self.avp.verify_tile_is_visable(_viewer_scores_text)
        self.avp.verify_tile_is_visable(_single_best_thing_text)
        self.avp.verify_tile_is_visable(_polarity_text)

        self.avp.verify_tile_is_not_visable(_emo_text)
        self.avp.verify_tile_is_not_visable(_details_text)
        self.avp.verify_tile_is_not_visable(_trace_text)
        self.avp.verify_tile_is_not_visable(_thumbnails_text)

    def test_activate_thumbnails_tile(self):
        self.avp.click_on_thumbnails()
        self.avp.verify_tile_is_visable("Thumbnails")

    def test_deactivate_thumbnails_tile(self):
        self.avp.click_on_thumbnails()
        self.avp.verify_tile_is_not_visable("Thumbnails")


    def test_brand_logo(self):

        self.avp.click_on_brand_logo("Brand: T-Mobile Wireless VIVA")
    # def test_move_tiles(self):
    #
    #     self.page.pause()
    #     #Click and drag to move this tile
    #     self.page.get_by_role("article").filter(has_text="View All Brand Recognition").get_by_role("button", name="").drag_to(
    #         self.page.get_by_role("article").filter(has_text="View All Viewer's Voice").get_by_role("button", name=""),
    #         source_position={"x": 0, "y": 0},
    #         target_position={"x": 372, "y": 20}
    #     )
    #     # self.page.get_by_role("article").filter(has_text="View All Brand Recognition").get_by_role("button", name="").click()
    #     # self.page.get_by_role("article").filter(has_text="View All Brand Recognition").get_by_role("button", name="").drag_to()
    #     # source.drag_to(
    #     #     target,
    #     #     source_position={"x": 34, "y": 7},
    #     #     target_position={"x": 10, "y": 20}
    #     # )