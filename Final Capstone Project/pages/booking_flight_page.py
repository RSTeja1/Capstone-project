from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BookFlightPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

    flights_loaded = (By.XPATH, "//button[contains(.,'Book Now')]")

    def book_second_flight(self):
        flights = self.wait.until(
            EC.presence_of_all_elements_located(self.flights_loaded)
        )

        if len(flights) < 2:
            raise AssertionError("Less than 2 flights found in search results")

        second_flight = flights[1]

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            second_flight
        )

        self.driver.execute_script("arguments[0].click();", second_flight)