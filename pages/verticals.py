class verticals:
    def __init__(self,page):
        self.page = page
        #page.wait_for_timeout(5000)
        self.verticals = page.locator('(//a[text()="Verticals"])[1]')
        self.trade = page.locator('//strong[text()="Trading"]')
        self.retail_ecomm = page.locator('//strong[text()="Retail and Ecommerce"]')
        self.health = page.locator('//strong[text()="Healthcare"]')
        self.fin = page.locator('//strong[text()="Fintech"]')
        self.custom = page.locator('//strong[text()="Custom App"]')

        # Drop down for trading

        self.stock = page.locator('(//a[text()="Stock Trading"])[1]')
        self.paper = page.locator('//a[text()="Paper Trading"]')
        self.cfd = page.locator('(//a[text()="CFD Trading"])[1]')
        self.app_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
        self.al = page.locator('//a[text()="Algo Trading"]')
        self.custm = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        self.web = page.locator('(//a[text()="Web Portal Trading"])[1]')

        self.trade_options = [self.stock,self.paper,self.cfd,self.app_dev,self.al,self.web]
    
    


        #Dropdown for retail_ecom
        self.ecom_web = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[1]')
        self.ecom_dev = page.locator('//a[text()="eCommerce App Development"]')

        self.retail_ecomm_options = [self.ecom_web,self.ecom_dev]
   

        #Dropdown for health 

        self.d_n = page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.health_app = page.locator('(//a[text()="Health tracking App"])[1]')

        self.health_options = [self.d_n,self.health_app]
    

        #Dropdown for fin

        self.pos_soft_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.cry = page.locator('(//a[text()="Crypto"])[1]')

        self.fin_options = [self.pos_soft_dev,self.cry]
    

        #Dropdown for cus 

        self.dad = page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
        self.hrm = page.locator('(//a[text()="HRM Development"])[1]')
        self.tra = page.locator('(//a[text()="Travel"])[1]')
        self.date_app = page.locator('(//a[text()="Dating App Development"])[1]')
        self.crm_usa = page.locator('(//a[text()="CRM Development USA"])[1]')
        self.crm_deve = page.locator('(//a[text()="CRM Development"])[1]')
        self.erp = page.locator('(//a[text()="ERP App Development"])[1]')
        self.e_learn = page.locator('(//a[text()="E-Learning"])[1]')
        self.real_est = page.locator('(//a[text()="Real Estate"])[1]')

        self.custom_options = [self.dad,self.hrm,self.tra,self.date_app,self.crm_usa,self.crm_deve,self.erp,self.e_learn,self.real_est]

    def trading_options_clicking(self):
        for i in self.trade_options:
            self.verticals.hover()
            self.trade.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()


    def retail_ecom_options_clicking(self):
        for i in self.retail_ecomm_options:
            self.verticals.hover()
            self.retail_ecomm.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def health_options_clicking(self):
        for i in self.health_options:
            self.verticals.hover()
            self.health.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def fin_options_clicking(self):
        for i in self.fin_options:
            self.verticals.hover()
            self.fin.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def custom_options_clicking(self):
        for i in self.custom_options:
            self.verticals.hover()
            self.custom.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
        
        
    