import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


class BookingDetailsPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)


    guest_firstname = (By.XPATH, "//input[@placeholder='Enter First Name']")
    guest_lastname = (By.XPATH, "//input[@placeholder='Enter Last Name']")
    country_code = (By.XPATH, "(//select[@x-model='primary_guest.country_code'])[1]")
    guest_phone = (By.XPATH, "//input[@placeholder='Enter Phone Number']")

    #guest details
    def fill_guest_details(self, row):

        try:
            # Wait until booking page loads
            booking_header = self.wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, "//h1[contains(text(),'Booking')]")
                )
            )

            assert booking_header.is_displayed(), "Booking page did not load"

            #title
            title = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "(//select)[1]"))
            )
            Select(title).select_by_visible_text(row["Title"])

            #first name
            first = self.driver.find_element(*self.guest_firstname)
            first.clear()
            first.send_keys(row["FirstName"])

            assert first.get_attribute("value") != "", "First Name not entered"

            #last name
            last = self.driver.find_element(*self.guest_lastname)
            last.clear()
            last.send_keys(row["LastName"])

            assert last.get_attribute("value") != "", "Last Name not entered"

            #email
            self.driver.execute_script("window.scrollBy(0,300)")

            #email
            email = self.wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//input[@x-model='primary_guest.email']")
                )
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});", email
            )

            email.clear()
            email.send_keys(str(row["Email"]))

            assert email.get_attribute("value") != "", "Email not entered"

            #country code
            country = self.wait.until(
                EC.presence_of_element_located(self.country_code)
            )

            Select(country).select_by_visible_text("IN +91")

            #phone
            phone = self.wait.until(
                EC.presence_of_element_located(self.guest_phone)
            )

            self.driver.execute_script(
                "arguments[0].value = arguments[1];",
                phone,
                str(row["Phone"])
            )

            assert phone.get_attribute("value") != "", "Phone number not entered"

        except AssertionError as ae:
            print("Assertion Error in Guest Details:", ae)
            raise

        except Exception as e:
            print("Error while filling guest details:", str(e))
            raise

    #passenger details

    def fill_passenger_details(self, row):

        try:

            #passenger section
            self.driver.execute_script("window.scrollBy(0,500)")

            #lead traveller
            nationality = self.wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, "(//select[contains(@x-model,'nationality')])[1]")
                )
            )

            Select(nationality).select_by_visible_text(row["Nationality"])

            #dob
            dob_day = self.driver.find_element(
                By.XPATH,
                "//label[contains(text(),'Date of Birth')]/following::select[1]"
            )
            Select(dob_day).select_by_visible_text(
                str(row["DOB_Day"]).zfill(2)
            )

            dob_month = self.driver.find_element(
                By.XPATH,
                "//label[contains(text(),'Date of Birth')]/following::select[2]"
            )

            month1 = row["DOB_Month"].strftime("%d %b")
            Select(dob_month).select_by_visible_text(month1)

            dob_year = self.driver.find_element(
                By.XPATH,
                "//label[contains(text(),'Date of Birth')]/following::select[3]"
            )
            Select(dob_year).select_by_visible_text(str(row["DOB_Year"]))

            #passport
            passport = self.wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "(//input[@placeholder='6 - 15 Numbers'])[1]")
                )
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                passport
            )

            passport.clear()
            passport.send_keys(str(row["Passport"]))

            assert passport.get_attribute("value") != "", "Passport not entered"

            #traveller 2 details
            self.driver.execute_script("window.scrollBy(0,400)")

            #title for traveller 2
            title2 = self.wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "(//select[@class='select'])[8]")
                )
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                title2
            )

            Select(title2).select_by_visible_text(
                str(row["Traveler2Title"])
            )


            first2 = self.wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "(//input[@placeholder='First Name'])[1]")
                )
            )

            first2.clear()
            first2.send_keys(row["Traveler2FirstName"])


            last2 = self.wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "(//input[@placeholder='Last Name'])[1]")
                )
            )

            last2.clear()
            last2.send_keys(row["Traveler2LastName"])


            nationality2 = self.driver.find_element(
                By.XPATH,
                "(//select[contains(@x-model,'nationality')])[2]"
            )

            Select(nationality2).select_by_visible_text(
                row["Traveler2Nationality"]
            )


            dob_day2 = self.driver.find_element(
                By.XPATH,
                "(//label[contains(text(),'Date of Birth')])[2]/following::select[1]"
            )

            Select(dob_day2).select_by_visible_text(
                str(row["Traveler2DOB_Day"]).zfill(2)
            )

            dob_month2 = self.driver.find_element(
                By.XPATH,
                "(//label[contains(text(),'Date of Birth')])[2]/following::select[2]"
            )

            month2 = row["Traveler2DOB_Month"].strftime("%d %b")

            Select(dob_month2).select_by_visible_text(month2)

            dob_year2 = self.driver.find_element(
                By.XPATH,
                "(//label[contains(text(),'Date of Birth')])[2]/following::select[3]"
            )

            Select(dob_year2).select_by_visible_text(
                str(row["Traveler2DOB_Year"])
            )


            passport2 = self.wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "(//input[@placeholder='6 - 15 Numbers'])[2]")
                )
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                passport2
            )

            passport2.clear()
            passport2.send_keys(
                str(row["Traveler2_Passport"])
            )

            assert passport2.get_attribute("value") != "", "Traveler 2 passport not entered"

        except AssertionError as ae:
            print("Assertion Error in Passenger Details:", ae)
            raise

        except Exception as e:
            print("Error while filling passenger details:", str(e))
            raise