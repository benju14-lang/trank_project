class portfolio:
    def __init__(self,page):
        self.page = page

        self.port = page.locator('//a[@href="https://www.tranktechnologies.com/portfolio"]')
        #self.port.click()
        
        self.ics_vm =page.locator('//a[@href="https://www.icshomework.in/"]')
        self.wings_vm = page.locator('//a[@href="https://www.wingspharma.com/"]')
        self.arenaani_vm =page.locator('//a[@href="https://arenasonipat.com/"]')
        self.home_vm = page.locator('//a[@href="https://home360stores.com/"]')
        #self.club_vm = page.locator('(//a[text()="View More"])[5]')
        self.cc_vm = page.locator('//a[@href="https://cordscable.tranktechnologies.com/"]') 

        self.portfolio_options = [self.ics_vm,self.wings_vm,self.arenaani_vm,self.home_vm,self.cc_vm]

    def portfolio_view_more_options_clicking(self):
        self.port.click()
        self.page.wait_for_timeout(3000)
        for i in self.portfolio_options:
            with self.page.expect_popup() as new_page_info:   
                i.click()                                     
            new_tab = new_page_info.value                     
            new_tab.wait_for_load_state("load")               
            new_tab.close()  
        