class contact:
    def __init__(self,page):
        self.page = page
        self.contact_us = page.locator('(//a[text()="Contact us"])[1]') 

        self.name = page.locator('(//input[@name="name"])[2]')
        self.email = page.locator('(//input[@name="email"])[2]')
        self.get_otp = page.locator('//button[@class="send-otp-btn"]')
        self.otp = page.locator('(//input[@name="otp"])[2]')
        self.company = page.locator('(//input[@name="company"])[2]')
        self.service = page.locator('(//select[@name="service"])[2]')
        self.phone = page.locator('(//input[@name="phone"])[2]')
        self.message = page.locator('(//textarea[@name="message"])[2]')

    def form_fill(self):
        self.contact_us.click()
        self.name.fill("testuser01")
        self.email.fill("testuser@test.com")
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.get_otp.click()
        self.page.wait_for_timeout(5000)
        self.otp.fill("123456")
        self.page.wait_for_timeout(5000)
        self.company.fill("TEST TECHNOLOGY")
        self.service.select_option(label="Web Development")
        self.phone.fill("9052469045")
        self.message.fill("Test address 123")
        self.page.wait_for_timeout(5000)