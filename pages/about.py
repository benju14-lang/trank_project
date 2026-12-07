class about:
    def __init__(self,page):
        self.page = page
        self.abt_us = page.locator('(//a[@href="https://www.tranktechnologies.com/about"])[1]')
        self.cms = page.locator('//a[@href="https://www.tranktechnologies.com/cms-website-development-company"]')
        self.ecomm = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[2]')
        self.ecom_toddle = page.locator('(//i[@class="fa fa-chevron-down text-red-2"])[1]')
        self.website = page.locator('//a[text()="Website Development"]')
        self.cwp = page.locator('//a[@href="https://www.tranktechnologies.com/custom-web-portal-development-company"]')
        self.map = page.locator('//a[@href="https://www.tranktechnologies.com/mobile-app-design-company"]')
        self.resp = page.locator('//a[@href="https://www.tranktechnologies.com/responsive-web-design-company"]')
        self.bid = page.locator('//a[@href="https://www.tranktechnologies.com/brand-identity-design-services-company"]')
        self.ios = page.locator('//a[@href="https://www.tranktechnologies.com/ios-mobile-app-development-company"]')
        self.android_main = page.locator('//a[@href="https://www.tranktechnologies.com/android-mobile-app-development-company"]')
        self.android_drop = page.locator('(//i[@class="fa fa-chevron-down text-red-2"])[1]')
        self.hmad = page.locator('//a[@href="https://www.tranktechnologies.com/hybrid-mobile-app-development-company"]')
        self.cpad = page.locator('//a[@href="https://www.tranktechnologies.com/cross-platform-mobile-app-development-company"]')
        self.pwad = page.locator('//a[@href="https://www.tranktechnologies.com/progressive-web-app-development-company"]')
        self.gd = page.locator('//a[@href="https://www.tranktechnologies.com/graphic-design-company"]')
        self.ld = page.locator('//a[@href="https://www.tranktechnologies.com/logo-design-company"]')
        self.bd = page.locator('//a[@href="https://www.tranktechnologies.com/banner-design-company"]')
        self.pd = page.locator('//a[@href="https://www.tranktechnologies.com/packaging-design-company"]')
        self.bcd = page.locator('//a[@href="https://www.tranktechnologies.com/business-cards-design-company"]')

    def about_options_clicking(self):
        self.abt_us.click()
        self.abt_us_options = [self.cms, self.cwp, self.map, self.resp, self.bid, self.ios, self.android_main, self.hmad, self.cpad, self.pwad, self.gd, self.ld, self.bd, self.pd, self.bcd]
        for i in self.abt_us_options :
            i.click()
            self.page.wait_for_timeout(3000)
            self.page.go_back()
            self.page.wait_for_timeout(3000)

        self.ecom_options = [self.website]
        for i in self.ecom_options :
            self.ecom_toddle.click()
            self.page.wait_for_timeout(1000)
            i.click()
            self.page.wait_for_timeout(3000)