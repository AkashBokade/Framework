from faker import Faker

from Utilities.Logger import log_generator_class
from Utilities.ReadProperties import ReadConfigClass
from pageObjects.Login_page import Login_Page_Class
from pageObjects.Registration_Page import Registration_Page_Class


class Test_User_Profile :
    email = ReadConfigClass.get_data_for_email()
    password = ReadConfigClass.get_data_for_password()
    login_url = ReadConfigClass.get_data_for_login_url()
    registration_url = ReadConfigClass.get_data_for_registration_url()
    log = log_generator_class.log_gen_method()

    def test_Credkart_login_001(self, browser_setup):
        #driver = webdriver.Firefox()
        self.log.debug("This is debug log")
        self.log.info("This is info log")
        self.log.warning("This is warning log")
        self.log.error("This is error log")
        self.log.critical("This is critical log")



        driver = browser_setup
        driver.get(self.login_url)

        if driver.title == "CredKart":
            print(f"You are landed on correct page and its title is {driver.title}")



            self.lp = Login_Page_Class(driver)
            # Enter Username

            # email = driver.find_element(By.XPATH, "//input[@id='email']")
            # email.send_keys(email_id)
            self.lp.Enter_Email(self.email)

            # Enter Password
            # password = driver.find_element(By.XPATH, "//input[@id='password']")
            # password.send_keys(pass_word)
            self.lp.Enter_Password(self.password)

            # Click on Login button
            # login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            # login_button.click()
            self.lp.Click_Login_Register_Button()

        #
        #     wait = WebDriverWait(driver, 5)
        #     try:
        #         wait.until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div[1]/p[1]")))
        #         element = driver.find_element(By.XPATH, "/html/body/div/div[1]/p[1]")
        #         print("User Login Successful")
        #         # driver.save_screenshot(f"User Login Successful_{email_id}.png")
        #         menu = driver.find_element(By.XPATH, "//a[@role='button']")
        #         menu.click()
        #         logout = driver.find_element(By.XPATH, "//a[normalize-space()='Logout']")
        #         logout.click()
        #
        #     except:
        #         print("User Login Fail")
        #         # driver.save_screenshot(f"User Login Fail_{email_id}.png")
        #         assert False, "User Login Fail"
        # else:
        #     print(f" You are landed on wrong page and its title is {driver.title}")

        if self.lp.verify_menu_button_visibility() == "pass":
            driver.save_screenshot(f"User Login Successful_{self.email}.png")
            self.lp.Click_Menu_button()
            self.lp.Click_Logout_button()
        else:
            driver.save_screenshot(f"User Login Fail_{self.email}.png")
            assert False, "User Login Fail"


    def test_Credkart_registration_002(self, browser_setup):

        driver = browser_setup

        driver.get(self.registration_url)
        fake_username = Faker().user_name()# New
        fake_email = Faker().email()# New
        password_data = "Credence_user_101@123"
        print(f"fake_username--> {fake_username}")# New
        print(f"fake_email--> {fake_email}")# New

        self.rp = Registration_Page_Class(driver)
        # Enter Username
        self.rp.Enter_Name(fake_username)
        # Enter Email
        self.rp.Enter_Email(fake_email)
        # Enter Password
        self.rp.Enter_Password(password_data)
        # Enter Confirm Password
        self.rp.Enter_Confirm_Password(password_data)
        # Click on register button
        self.rp.Click_Login_Register_Button()

        if self.rp.verify_menu_button_visibility() == "pass":
            driver.save_screenshot(f".\\Screenshots\\ User Registration Successful_{fake_username}.png")
            self.rp.Click_Menu_button()
            self.rp.Click_Logout_button()
        else:
            driver.save_screenshot(f"User Registration Fail_{fake_username}.png")
            assert False, "User Registration Fail"

