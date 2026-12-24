import os
import re
from contextlib import contextmanager

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


VOTE_URL = "http://127.0.0.1:8082"
RESULT_URL = "http://127.0.0.1:8083"

SCREENSHOT_DIR = "screenshots"

os.makedirs(SCREENSHOT_DIR, exist_ok=True)


# Configure Selenium WebDriver
@contextmanager
def browser(test_name):

    options = Options()

    options.add_argument("--headless=new")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)

    try:
        yield driver

    except Exception:
        screenshot_path = os.path.join(
            SCREENSHOT_DIR,
            test_name + ".png"
        )

        driver.save_screenshot(screenshot_path)

        print("Failure screenshot saved:", screenshot_path)

        raise

    finally:
        driver.quit()


# Read the current vote count
def get_vote_count(driver):

    def read_count(d):
        text = d.find_element(By.ID, "result").text.strip()

        if text == "No votes yet":
            return (0,)

        match = re.fullmatch(r"(\d+) votes?", text)

        if match:
            return (int(match.group(1)),)

        return False

    return WebDriverWait(driver, 20).until(read_count)[0]


# FT-01: Verify voting homepage
def test_voting_homepage():

    with browser("FT01_Homepage") as driver:

        driver.get(VOTE_URL)

        WebDriverWait(driver, 15).until(
            EC.title_contains("Cats vs Dogs")
        )

        assert "Cats vs Dogs" in driver.title


# FT-02: Verify voting buttons
def test_voting_buttons():

    with browser("FT02_Buttons") as driver:

        driver.get(VOTE_URL)

        cats = driver.find_element(By.ID, "a")
        dogs = driver.find_element(By.ID, "b")

        assert cats.is_displayed()
        assert dogs.is_displayed()

        assert cats.is_enabled()
        assert dogs.is_enabled()

        assert cats.text.lower() == "cats"
        assert dogs.text.lower() == "dogs"


# FT-03: Verify Cats vote submission
def test_vote_cats():

    with browser("FT03_CatsVote") as driver:

        driver.get(VOTE_URL)

        button = driver.find_element(By.ID, "a")

        button.click()

        WebDriverWait(driver, 15).until(
            EC.staleness_of(button)
        )

        assert driver.execute_script(
            "return window.vote;"
        ) == "a"


# FT-04: Verify Dogs vote submission
def test_vote_dogs():

    with browser("FT04_DogsVote") as driver:

        driver.get(VOTE_URL)

        button = driver.find_element(By.ID, "b")

        button.click()

        WebDriverWait(driver, 15).until(
            EC.staleness_of(button)
        )

        assert driver.execute_script(
            "return window.vote;"
        ) == "b"


# FT-05: Verify results page
def test_results_page():

    with browser("FT05_ResultsPage") as driver:

        driver.get(RESULT_URL)

        WebDriverWait(driver, 15).until(
            EC.title_contains("Result")
        )

        assert "Result" in driver.title

        assert get_vote_count(driver) >= 0


# FT-06: Verify vote reflected in results
def test_vote_reflected_in_results():

    with browser("FT06_VoteResults") as driver:

        driver.get(RESULT_URL)

        initial_count = get_vote_count(driver)

        driver.get(VOTE_URL)

        button = driver.find_element(By.ID, "a")

        button.click()

        WebDriverWait(driver, 15).until(
            EC.staleness_of(button)
        )

        driver.get(RESULT_URL)

        expected_count = initial_count + 1

        WebDriverWait(driver, 30).until(
            lambda d: get_vote_count(d) == expected_count
        )

        assert get_vote_count(driver) == expected_count
