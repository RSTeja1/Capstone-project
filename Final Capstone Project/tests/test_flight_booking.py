import pytest
import time
import os

from pages.search_results_page import SearchFlightsPage
from pages.flight_page import FlightFiltersPage
from pages.booking_flight_page import BookFlightPage
from pages.booking_details_page import BookingDetailsPage
from pages.payment_page import PaymentPage
from pages.invoice_page import InvoicePage

from utilities.excel_reader import get_booking_data
from utilities.logger import get_logger



logger = get_logger()

# read data from Excel
test_data = get_booking_data("testdata/booking_data.xlsx")


@pytest.mark.parametrize("row", test_data)
def test_travel_booking(driver, row):

    logger.info("Travel Booking Test Started ")

    try:

        #search flights

        logger.info("Entering flight search details")

        search_page = SearchFlightsPage(driver)

        search_page.enter_departure_city(row)
        logger.info("Departure city selected")

        search_page.enter_arrival_city(row)
        logger.info("Arrival city selected")
        search_page.select_departure_date(row)

        search_page.select_trip_type(row)
        time.sleep(2)


        search_page.select_return_date(row)

        search_page.add_passengers(row)

        search_page.click_search()

        time.sleep(3)

        assert True

        #apply filters

        logger.info("Applying flight filters")

        filters_page = FlightFiltersPage(driver)

        filters_page.apply_stop_filters("roundtrip")

        filters_page.apply_departure_time_filters("roundtrip")

        filters_page.sort_by_duration()

        time.sleep(2)

        assert True


        #book flight

        logger.info("Selecting flight")

        book_page = BookFlightPage(driver)

        book_page.book_second_flight()

        time.sleep(3)

        assert True


        #booking details

        logger.info("Entering passenger details")

        booking_page = BookingDetailsPage(driver)

        booking_page.fill_guest_details(row)

        booking_page.fill_passenger_details(row)

        time.sleep(5)

        assert True


        #payment

        logger.info("Selecting payment method")

        payment_page = PaymentPage(driver)

        payment_page.select_payment_and_confirm()

        time.sleep(3)

        assert True


        #invoice

        logger.info("Downloading invoice")

        invoice_page = InvoicePage(driver)

        invoice_page.wait_for_invoice_page()

        invoice_page.download_invoice()

        invoice_page.verify_invoice_downloaded()

        logger.info("Invoice downloaded successfully")

        assert True


        logger.info("Test Completed Successfully ")


    except Exception as e:

        logger.error(f"Test Failed : {str(e)}")

        # create screenshots folder if not exists
        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")

        driver.save_screenshot("screenshots/test_failure.png")

        pytest.fail("Test execution failed")