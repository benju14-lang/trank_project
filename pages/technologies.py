class technologies:
    def __init__(self,page):
        self.page = page
        self.technologies = page.locator('(//a[text()="Technologies"])[1]')
        self.ecom = page.locator('//strong[text()="eCommerce Development"]')
        self.mobile_app = page.locator('//strong[text()="Mobile App Development"]')
        #self.ai = page.locator('//strong[text()="Artificial Intelligence"]')

        # drop down for ecom

        self.mage = page.locator('//a[text()="Magento Development"]')
        self.open_dev = page.locator('(//a[text()="Opencart Development"])[1]')
        self.code_ign = page.locator('(//a[text()="Codeigniter Development"])[1]')
        self.word_dev = page.locator('(//a[text()="WordPress Development"])[1]')
        self.big_comm = page.locator('(//a[text()="Big Commerce"])[1]')
        self.shop_dev = page.locator('(//a[text()="Shopify Development"])[1]')
        self.cs_cart_dev = page.locator('(//a[text()="CS-Cart Development"])[1]')
        self.no_j_dev = page.locator('(//a[text()="Node JS Development"])[1]')
        self.nop_comm = page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        self.wo_comm = page.locator('(//a[text()="Woo Commerce"])[1]')
        self.lar_dev = page.locator('(//a[text()="Laravel Development"])[1]')
        self.pres_dev = page.locator('(//a[text()="Prestashop Development"])[1]')
        self.dru_dev = page.locator('(//a[text()="Drupal Development"])[1]')
        self.wi_dev = page.locator('(//a[text()="Wix Development"])[1]')
        self.joo_dev = page.locator('(//a[text()="Joomla Development"])[1]')
        self.re_js_dev = page.locator('(//a[text()="React JS Development"])[1]')
        self.exx_dev = page.locator('(//a[text()="Express JS Development"])[1]')

        self.ecom_options = [self.mage,self.open_dev,self.code_ign,self.word_dev,self.big_comm,self.shop_dev,self.cs_cart_dev,self.no_j_dev,self.nop_comm,self.wo_comm,self.lar_dev,self.pres_dev,self.dru_dev,self.wi_dev,self.joo_dev,self.re_js_dev,self.exx_dev]
        

        #dropdown for mobile app deve

        self.reac_na = page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        self.enter_mob = page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
        self.xama_mob = page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
        self.kot_mob = page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
        self.flu_mob = page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
        self.ion_app = page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
        self.swi_app = page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
        self.app_bok = page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')

        self.mobile_app_options = [self.reac_na,self.enter_mob,self.xama_mob,self.kot_mob,self.flu_mob,self.ion_app,self.swi_app,self.app_bok]

    def ecom_options_clicking(self):
        for i in self.ecom_options:
            self.technologies.hover()
            self.ecom.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def mobile_app_options_clicking(self):
        for i in self.mobile_app_options:
                self.technologies.hover()
                self.mobile_app.hover()
                i.click()
                self.page.wait_for_load_state("load")
                self.page.go_back()
    

    
