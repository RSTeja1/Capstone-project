import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os


@pytest.fixture
def driver():

    # project folder path
    project_path = os.getcwd()

    # create downloads folder inside project
    download_path = os.path.join(project_path, "downloads")

    if not os.path.exists(download_path):
        os.makedirs(download_path)

    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")

    prefs = {
        "download.default_directory": download_path,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "plugins.always_open_pdf_externally": True
    }

    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=options)
    driver.get("https://phptravels.net/flights")

    yield driver

    driver.quit()