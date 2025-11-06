from playwright.sync_api import expect


class EmoReferencePage:
    def __init__(self, page):
        self.ace_emo_title =                page.get_by_role("heading", name="Ace Emo Reference")
        self.brandfail_column =             page.get_by_text("Brandfail", exact=True)
        self.dishonest_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Dishonest", exact=True)
        self.incredulous_sub_column =       page.locator("#nlphelpdoc--reactdom").get_by_text("Incredulous", exact=True)
        self.brandtastic_column =           page.locator("#nlphelpdoc--reactdom").get_by_text("Brandtastic", exact=True)
        self.conscience_column =            page.get_by_text("Conscience", exact=True)
        self.corporate_respon_sub_column =  page.get_by_text("Corporate Responsibility", exact=True)
        self.green_sub_column =             page.locator("#nlphelpdoc--reactdom").get_by_text("Green", exact=True)
        self.philantropy_sub_column =       page.locator("#nlphelpdoc--reactdom").get_by_text("Philanthropy", exact=True)
        self.credible_column =              page.get_by_text("Credible", exact=True)
        self.authentic_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Authentic", exact=True)
        self.hate_column =                  page.get_by_text("Hate", exact=True)
        self.awful_sub_column =             page.locator("#nlphelpdoc--reactdom").get_by_text("Awful", exact=True)
        self.eerie_sub_column =             page.locator("#nlphelpdoc--reactdom").get_by_text("Eerie", exact=True)
        self.gross_sub_column =             page.locator("#nlphelpdoc--reactdom").get_by_text("Gross", exact=True)
        self.irksome_sub_column =           page.locator("#nlphelpdoc--reactdom").get_by_text("Irksome", exact=True)
        self.inappropriate_sub_column =     page.locator("#nlphelpdoc--reactdom").get_by_text("Inappropriate", exact=True)
        self.preachy_sub_column =           page.locator("#nlphelpdoc--reactdom").get_by_text("Preachy", exact=True)
        self.wtf_sub_column =               page.locator("#nlphelpdoc--reactdom").get_by_text("WTF", exact=True)
        self.heart_column =                 page.get_by_text("Heart", exact=True)
        self.cute_sub_column =              page.locator("#nlphelpdoc--reactdom").get_by_text("Cute", exact=True)
        self.heartfelt_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Heartfelt", exact=True)
        self.inspiring_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Inspiring", exact=True)
        self.narrative_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Narrative", exact=True)
        self.nostalgic_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Nostalgic", exact=True)
        self.powerful_sub_column =          page.locator("#nlphelpdoc--reactdom").get_by_text("Powerful", exact=True)
        self.wholesome_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Wholesome", exact=True)
        self.humor_column =                 page.get_by_text("Humor", exact=True)
        self.funny_sub_column =             page.locator("#nlphelpdoc--reactdom").get_by_text("Funny", exact=True)
        self.logical_column =               page.get_by_text("Logical", exact=True)
        self.clear_n_concise_sub_column =   page.get_by_text("Clear & Concise", exact=True)
        self.convincing_sub_column =        page.locator("#nlphelpdoc--reactdom").get_by_text("Convincing", exact=True)
        self.learning_sub_column =          page.locator("#nlphelpdoc--reactdom").get_by_text("Learning", exact=True)
        self.sensible_column =              page.get_by_text("Sensible", exact=True)
        self.value_sub_column =             page.locator("#nlphelpdoc--reactdom").get_by_text("Value", exact=True)
        self.unconventional_column =        page.get_by_text("Unconventional", exact=True)
        self.ingenious_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Ingenious", exact=True)
        self.left_field_sub_column =        page.locator("#nlphelpdoc--reactdom").get_by_text("Left Field", exact=True)
        self.memorable_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Memorable", exact=True)
        self.quirky_sub_column =            page.locator("#nlphelpdoc--reactdom").get_by_text("Quirky", exact=True)
        self.helpful_column =               page.get_by_text("Helpful", exact=True)
        self.convenient_sub_column =        page.locator("#nlphelpdoc--reactdom").get_by_text("Convenient", exact=True)
        self.striking_column =              page.get_by_text("Striking", exact=True)
        self.cool_sub_column =              page.locator("#nlphelpdoc--reactdom").get_by_text("Cool", exact=True)
        self.upscale_sub_column =           page.locator("#nlphelpdoc--reactdom").get_by_text("Upscale", exact=True)
        self.adfail_column =                page.get_by_text("Adfail", exact=True)
        self.boring_sub_column =            page.locator("#nlphelpdoc--reactdom").get_by_text("Boring", exact=True)
        self.dislike_sub_column =           page.locator("#nlphelpdoc--reactdom").get_by_text("Dislike", exact=True)
        self.frenetic_sub_column =          page.locator("#nlphelpdoc--reactdom").get_by_text("Frenetic", exact=True)
        self.sexist_sub_column =            page.locator("#nlphelpdoc--reactdom").get_by_text("Sexist", exact=True)
        self.tired_sub_column =             page.locator("#nlphelpdoc--reactdom").get_by_text("Tired", exact=True)
        self.waste_of_sub_column =          page.locator("#nlphelpdoc--reactdom").get_by_text("Waste Of", exact=True)
        self.adtastic_column =              page.get_by_text("Adtastic").first
        self.adtastic_sub_column =          page.locator("span").filter(has_text="Adtastic")
        self.love_it_sub_column =           page.get_by_text("Love It", exact=True)
        self.craving_column =               page.get_by_text("Craving", exact=True)
        self.thirsty_sub_column =           page.locator("#nlphelpdoc--reactdom").get_by_text("Thirsty", exact=True)
        self.yummy_sub_column =             page.locator("#nlphelpdoc--reactdom").get_by_text("Yummy", exact=True)
        self.hook_column =                  page.get_by_text("Hook", exact=True)
        self.arresting_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Arresting", exact=True)
        self.curiosity_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Curiosity", exact=True)
        self.energetic_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Energetic", exact=True)
        self.exciting_sub_column =          page.locator("#nlphelpdoc--reactdom").get_by_text("Exciting", exact=True)
        self.pg13_column =                  page.get_by_text("PG13", exact=True)
        self.risque_sub_column =            page.get_by_text("Risque", exact=True)
        self.sexy_sub_column =              page.locator("#nlphelpdoc--reactdom").get_by_text("Sexy", exact=True)
        self.viseral_column =               page.get_by_text("Visceral", exact=True)
        self.audio_sub_column =             page.locator("#nlphelpdoc--reactdom").get_by_text("Audio", exact=True)
        self.cinematic_sub_column =         page.locator("#nlphelpdoc--reactdom").get_by_text("Cinematic", exact=True)
        self.colorful_sub_column =          page.locator("#nlphelpdoc--reactdom").get_by_text("Colorful", exact=True)
        self.soothing_sub_column =          page.locator("#nlphelpdoc--reactdom").get_by_text("Soothing", exact=True)
        self.surreal_sub_column =           page.locator("#nlphelpdoc--reactdom").get_by_text("Surreal", exact=True)
        self.num_of_emo_ref_headers =       page.locator("//nav[@class='ScrollSpyDoc__nav']/div")


    def verify_ace_pop_up(self):
        expect(self.ace_emo_title).to_be_visible(timeout=5000)

    def verify_num_of_emos(self):
        expect(self.num_of_emo_ref_headers).to_have_count(22)

    def verify_brandfail_subcategories(self):
        self.brandfail_column.click()
        expect(self.dishonest_sub_column).to_be_visible()
        expect(self.incredulous_sub_column).to_be_visible()

    def verify_conscience_subcategories(self):
        self.conscience_column.click()
        expect(self.corporate_respon_sub_column).to_be_visible()
        expect(self.green_sub_column).to_be_visible()
        expect(self.philantropy_sub_column).to_be_visible()

    def verify_credible_subcategories(self):
        self.credible_column.click()
        expect(self.authentic_sub_column).to_be_visible()

    def verify_hate_subcategories(self):
        self.hate_column.click()
        expect(self.awful_sub_column).to_be_visible()
        expect(self.eerie_sub_column).to_be_visible()
        expect(self.gross_sub_column).to_be_visible()
        expect(self.irksome_sub_column).to_be_visible()
        expect(self.inappropriate_sub_column).to_be_visible()
        expect(self.preachy_sub_column).to_be_visible()
        expect(self.wtf_sub_column).to_be_visible()

    def verify_heart_subcategories(self):
        self.heart_column.click()
        expect(self.cute_sub_column).to_be_visible()
        expect(self.heartfelt_sub_column).to_be_visible()
        expect(self.inspiring_sub_column).to_be_visible()
        expect(self.narrative_sub_column).to_be_visible()
        expect(self.nostalgic_sub_column).to_be_visible()
        expect(self.powerful_sub_column).to_be_visible()
        expect(self.wholesome_sub_column).to_be_visible()

    def verify_humor_subcategories(self):
        self.humor_column.click()
        expect(self.funny_sub_column).to_be_visible()

    def verify_logical_humor_subcategories(self):
        self.logical_column.click()
        expect(self.clear_n_concise_sub_column).to_be_visible()
        expect(self.convincing_sub_column).to_be_visible()
        expect(self.learning_sub_column).to_be_visible()

    def verify_sensible_categories(self):
        self.sensible_column.click()
        expect(self.value_sub_column).to_be_visible()

    def verify_unconventional_categories(self):
        self.unconventional_column.click()
        expect(self.ingenious_sub_column).to_be_visible()
        expect(self.left_field_sub_column).to_be_visible()
        expect(self.memorable_sub_column).to_be_visible()
        expect(self.quirky_sub_column).to_be_visible()

    def verify_helpful_categories(self):
        self.helpful_column.click()
        expect(self.convenient_sub_column).to_be_visible()

    def verify_striking_categories(self):
        self.striking_column.click()
        expect(self.cool_sub_column).to_be_visible()
        expect(self.upscale_sub_column).to_be_visible()

    def verify_adfail_categories(self):
        self.adfail_column.click()
        expect(self.boring_sub_column).to_be_visible()
        expect(self.dislike_sub_column).to_be_visible()
        expect(self.frenetic_sub_column).to_be_visible()
        expect(self.sexist_sub_column).to_be_visible()
        expect(self.tired_sub_column).to_be_visible()
        expect(self.waste_of_sub_column).to_be_visible()

    def verify_adtastic_categories(self):
        self.adtastic_column.click()
        expect(self.adtastic_sub_column).to_be_visible()
        expect(self.love_it_sub_column).to_be_visible()

    def verify_craving_categories(self):
        self.craving_column.click()
        expect(self.thirsty_sub_column).to_be_visible()
        expect(self.yummy_sub_column).to_be_visible()

    def verify_hook_categories(self):
        self.hook_column.click()
        expect(self.arresting_sub_column).to_be_visible()
        expect(self.curiosity_sub_column).to_be_visible()
        expect(self.energetic_sub_column).to_be_visible()
        expect(self.exciting_sub_column).to_be_visible()

    def verify_pg13_categories(self):
        self.pg13_column.click()
        expect(self.risque_sub_column).to_be_visible()
        expect(self.sexy_sub_column).to_be_visible()

    def verify_visceral_categories(self):
        self.viseral_column.click()
        expect(self.audio_sub_column).to_be_visible()
        expect(self.cinematic_sub_column).to_be_visible()
        expect(self.colorful_sub_column).to_be_visible()
        expect(self.soothing_sub_column).to_be_visible()
        expect(self.surreal_sub_column).to_be_visible()

