class country:
    def __init__(self,page):
        self.page = page

    def country_options_clicking(self):
        self.page.locator('//select[@id="countrySelector"]').click()
        self.page.locator('//select[@id="countrySelector"]').select_option("UAE")
        self.page.wait_for_load_state("load")
        self.page.wait_for_timeout(2000)
        self.page.locator('//select[@id="countrySelector"]').click()
        self.page.locator('//select[@id="countrySelector"]').select_option("USA")
        self.page.wait_for_load_state("load")
        self.page.wait_for_timeout(2000)
        self.page.locator('//select[@id="countrySelector"]').click()
        self.page.locator('//select[@id="countrySelector"]').select_option("India")
        self.page.wait_for_timeout(2000)

        #self.country_options =[self.UAE,self.USA,self.India]

    # def country_options_clicking(self):
    #     for i in self.country_options:
    #         i.click()
    #         self.page.wait_for_load_state("load")
    #         self.page.go_back()