from playwright.sync_api import expect


class AceOutcomes:

    def __init__(self, page):
        self.page_obj = page
        self.outcomes_tab = page.get_by_role("link", name="NEW Outcomes")
        self.simple_view_chart_title = page.get_by_text("Purchase Intent Impact by Component Scores")
        self.detailed_view_chart_title = page.get_by_text("Purchase Intent Impact by Component Scores")
        self.y_axis = page.locator("text").filter(has_text="Purchase Intent Impact")
        self.likeability_text = page.locator("text").filter(has_text="Likeability")
        self.information_text = page.locator("text").filter(has_text="Information")
        self.relevance_text = page.locator("text").filter(has_text="Relevance")
        self.attention_text = page.locator("text").filter(has_text="Attention")
        self.change_text = page.locator("text").filter(has_text="Change")
        # self.optimal_profile_legend = page.get_by_text("Optimal Profile")
        self.optimal_profile_legend = page.get_by_text("Optimal Profile")
        self.actual_profile_legend = page.get_by_text("Actual Profile", exact=True)
        self.p_value_prompt = page.get_by_text("p-value:")
        # self.p_value = page.locator("//span[@title='p value']")
        # self.p_value = page.locator("(//div[@data-testid='Ad_Correlation_Simple_Vis']/header/div[2]/b)[1]")
        # self.p_value = page.get_by_test_id("p-value-raw")
        self.p_value = page.locator("//b[@data-testid='p-value-raw']/text()")
        self.r_value_prompt = page.get_by_text("correlation:")
        self.r_value = page.locator("//span[@title='r value']")
        self.brand_view_button = page.get_by_role("button", name="Brand View")
        self.detailed_view_button = page.locator("//div[@class='PodButtons--withClose']/button[2]")
        self.x_axis_detailed_view = page.get_by_text("Component Score Profile")
        # self.about_button = page.locator(".MuiButtonBase-root").first
        self.about_button = page.locator("(//div[@class='upperToolbar']/div/button)[1]")
        # self.about_txt = page.get_by_text("About").first
        self.about_ace_outcomes_title = page.get_by_text("About Ace Outcomes")
        self.about_body_text = page.get_by_text("The Outcomes module is designed to help creative teams predict and "
                                                "drive desired")
        self.x_about_button = page.locator(".MuiSvgIcon-root[data-testid='CloseIcon']")
        self.detailed_view_x_axis = page.get_by_test_id("CorrelationBarChart").get_by_text("Purchase Intent Impact")
        self.slice_button = page.get_by_role("button", name="Slice:")
        self.demographics_option = page.get_by_role("button", name="Slice:")
        self.gender_option = page.get_by_text("Gender").nth(1)
        self.optimal_insights_text = page.get_by_text("This ad is likely to drive Purchase Intent due to its focus on "
                                                      "Relevance and Information while minimizing Attention.")
        # self.reconsider_insights_text = page.get_by_text("This ad is unlikely to drive Purchase Intent due to its "
        #                                                  "focus on Attention while minimizing its focus on Relevance "
        #                                                  "and Information.")
        self.reconsider_insights_text = page.locator("//p[text()='Data is inconclusive. Unable to create an optimal "
                                                     "profile for this brand, date range and sample combination.']")
        # self.room_to_improve_insights_text = page.locator("//div[contains(@class,'Recommendation')]/p")
        self.room_to_improve_insights_text = page.get_by_text("This ad tested poorly for Purchase Intent, but it does "
                                                              "share qualities with other ads that do perform well. "
                                                              "Proceed with caution. The optimal profile is composed "
                                                              "of ")
        # self.inconclusive_insights_text = page.get_by_text("This ad scored well for Purchase Intent, but it does not "
        #                                                    "share the same qualities of other top performing ads. "
        #                                                    "It's worthy of further exploration.")
        self.insight_text_locator = page.locator("//div[contains(@class,'Recommendation')]/p")
        # self.inconclusive_insights_text = page. get_by_text(
        #     "This ad scored well for Purchase Intent, but it does not share the same qualities of other top "
        #     "performing ads. It's worthy of further exploration.")

        self.inconclusive_insights_text = page.locator("//div[contains(@class,'Recommendation')]/p[contains(text("
                                                       "), \"This ad scored well for Purchase Intent, but it does not "
                                                       "share the same qualities of other top performing ads. It's "
                                                       "worthy of further exploration. The optimal profile is "
                                                       "composed of\")]")

        self.no_purchase_intent_text = page.get_by_text("This ad was tested prior to Purchase Intent data being "
                                                        "collected.")

        self.optimal_profile_brand_view_text = page.get_by_text("Optimal Profile: Component Scores")
        self.detailed_view_for_brand_view = page.locator("//div[@class='PodButtons']/button[2]")
        self.detailed_view_y_axis_brand_view = page.get_by_test_id("OutcomesBrandViewCombinedDetailedColumnChart").get_by_text("Purchase Intent Impact")
        # self.not_enough_data_text = page.get_by_text("The optimal profile for this brand and date range has too few "
        #                                              "ads to be reliable.")
        self.not_enough_data_text = page.get_by_text("Data is inconclusive. Unable to create an optimal "
                                                     "profile for this brand, date range and sample "
                                                     "combination.")
        self.bar_chart = page.locator(".highcharts-background")

        self.detailed_view_inconclusive_graph_text = page.get_by_text("Inconclusive")
        self.detailed_view_optimal_graph_text = page.get_by_test_id("CorrelationScatterPlotChart").get_by_text(
            "Optimal")
        self.detailed_view_reconsider_graph_text = page.get_by_text("Reconsider")
        self.detailed_view_room_to_improve_graph_text = page.get_by_text("Room to Improve")

    def click_outcomes_tab(self):
        self.outcomes_tab.click()

    def verify_outcomes_tab(self):
        expect(self.outcomes_tab).to_be_visible(timeout=20000)

    def verify_simple_chart_title(self):
        expect(self.simple_view_chart_title).to_be_visible()

    def verify_simple_view_y_axis(self):
        expect(self.y_axis.first).to_be_visible()

    def verify_simple_view_legend(self):
        expect(self.optimal_profile_legend).to_be_visible()
        expect(self.actual_profile_legend).to_be_visible()

    def return_p_value(self):
        expect(self.p_value_prompt).to_be_visible()
        # p_value = self.p_value.text_content()
        # print(p_value)
        # number = p_value.split()[1]
        # return number

    def return_r_value(self):
        expect(self.r_value_prompt).to_be_visible()
        # r_value = self.r_value.text_content()
        # number = r_value.split()[4]
        # return number

    def verify_simple_view_x_axis(self):
        expect(self.likeability_text).to_be_visible()
        expect(self.information_text).to_be_visible()
        expect(self.relevance_text).to_be_visible()
        expect(self.attention_text).to_be_visible()
        expect(self.change_text).to_be_visible()

    def click_brand_view_button(self):
        self.brand_view_button.click()

    def click_detailed_view_button(self):
        self.detailed_view_button.click()

    def verify_detailed_chart_title(self):
        expect(self.detailed_view_chart_title).to_be_visible()

    def verify_x_axis_detailed_view(self):
        expect(self.x_axis_detailed_view).to_be_visible()

    def click_about_button(self):
        self.about_button.click()

    def click_x_about_button(self):
        self.x_about_button.click()

    def verify_about_info(self):
        expect(self.about_button).to_be_visible()
        # expect(self.about_txt).to_be_visible()
        self.click_about_button()
        expect(self.about_ace_outcomes_title).to_be_visible(timeout=20000)
        expect(self.about_body_text).to_be_visible()
        self.click_x_about_button()

    def verify_x_axis_detailed_view_2(self):
        expect(self.detailed_view_x_axis).to_be_visible()

    # def click_slice_button(self, option):
    #     self.slice_button.click()
    #     self.demographics_option.click()
    #     self.get_slice_state()
    def verify_optimal_insights_msg(self):
        expect(self.optimal_insights_text).not_to_be_visible()

    def verify_reconsider_insights_msg(self):
        #        self.insight_text_locator.wait_for()
        expect(self.reconsider_insights_text).to_be_visible()
        # expect(self.bar_chart).to_be_visible()
        # expect(self.reconsider_insights_text).not_to_contain_text(
        #     "This ad is unlikely to drive Purchase Intent due to its "
        #     "focus on Attention while minimizing Relevance and "
        #     "Information.")

    def verify_room_to_improve_insights_msg(self):
        # expect(self.insight_text_locator).not_to_contain_text("unlikely", timeout=10000)
        expect(self.room_to_improve_insights_text).not_to_be_visible()
        # rti_text = self.room_to_improve_insights_text.text_content()
        # expect(self.room_to_improve_insights_text).not_to_contain_text(
        #     "This ad tested poorly for Purchase Intent, but it "
        #     "does share qualities with other ads that do "
        #     "perform well. Proceed with caution")

    def verify_inconclusive_insights_msg(self):
        # self.insight_text_locator.wait_for()
        expect(self.inconclusive_insights_text).not_to_be_visible(timeout=20000)

    def verify_no_purchase_intent_msg(self):
        expect(self.no_purchase_intent_text).to_be_visible()

    def verify_brand_view_optimal_profile_title(self):
        expect(self.optimal_profile_brand_view_text).to_be_visible()

    def click_detailed_view_in_brand_view(self):
        self.detailed_view_for_brand_view.click()

    def verify_brand_view_y_axis_scatterplot(self):
        expect(self.detailed_view_y_axis_brand_view).to_be_visible(timeout=20000)

    def verify_not_enough_data_msg(self):
        expect(self.not_enough_data_text).to_be_visible()

    def verify_barchart(self):
        expect(self.bar_chart).to_be_visible(timeout=20000)

    def verify_chart_messages(self):
        expect(self.detailed_view_inconclusive_graph_text).not_to_be_visible()
        expect(self.detailed_view_optimal_graph_text).not_to_be_visible()
        expect(self.detailed_view_reconsider_graph_text).not_to_be_visible()
        expect(self.detailed_view_room_to_improve_graph_text).not_to_be_visible()
