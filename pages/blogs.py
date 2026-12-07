class blogs:
    def __init__(self,page):
        self.page = page
        self.blo = page.locator('(//a[text()="Blog"])[1]')
        self.categorie = page.locator('//div[text()="Categories"]')
        self.blo.click()

        self.app_devel = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/app-development/"])[1]')
        self.ai_1 = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/artificial-intelligence/"]')
        self.cm = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/content-marketing/"]')
        self.crm_d = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/crm-development/"]')
        self.dm = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/digital-marketing/"]')
        self.ecom_d = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ecommerce-development/"])[1]')
        self.email_mar = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/email-marketing/"]')
        self.graphic_des = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/graphic-design/"])[1]')
        self.software_it = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/software-it-company/"]')
        self.soft_deve = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/software-development/"]')
        self.ui_ux_des = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ui-ux-design/"])[1]')
        self.web_deve = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/web-development/"])[1]')

        self.categorie_options = [self.app_devel,self.ai_1,self.cm,self.crm_d,self.dm,self.ecom_d,self.email_mar,self.graphic_des,self.software_it,self.soft_deve,self.ui_ux_des,self.web_deve]

    def categorie_options_clicking(self):
        self.blo.click()
        for i in self.categorie_options:
            self.categorie.click()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()