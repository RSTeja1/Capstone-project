import os
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InvoicePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 40)

    download_invoice_button = (
        By.XPATH,
        "//div[@class='btn light w-full flex items-center justify-start gap-2 cursor-pointer']"
    )

    def wait_for_invoice_page(self):
        self.wait.until(
            EC.visibility_of_element_located(self.download_invoice_button)
        )
        print("Invoice page loaded successfully")

    def download_invoice(self):

        button = self.wait.until(
            EC.element_to_be_clickable(self.download_invoice_button)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", button
        )

        button.click()

        print("Invoice download clicked")

        time.sleep(5)


    def verify_invoice_downloaded(self):

        downloads_folder = os.path.join(os.getcwd(), "downloads")

        timeout = 40
        start_time = time.time()

        while time.time() - start_time < timeout:

            files = os.listdir(downloads_folder)

            for file in files:
                if file.endswith(".pdf"):
                    print("Invoice downloaded:", file)
                    return True

            time.sleep(3)

        raise Exception("Invoice not downloaded")