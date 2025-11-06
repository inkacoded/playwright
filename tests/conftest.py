import os
import pytest
from configparser import ConfigParser
from pages.Login.login_page import LoginPage
from dotenv import load_dotenv, find_dotenv
import sys
import yaml
import requests
import json

# Function Scope: These fixtures are created when requested in a test function and destroyed when the test ends
# 1. context: new browser context for a test
# 2. page: New browser page for a test.
# Session Scope: These fixtures are created when requested in a test function and destroyed when all tests end
# 1. playwright: Playwright instance.
# 2. browser_type: BrowserType instance of the current browser.
# 3. browser: Browser instance launched by Playwright.
# 4. browser_name: Browser name as string.
# 5. browser_channel: Browser channel as string.
# 6. is_chromium, is_webkit, is_firefox: Booleans for the respective browser types.
DOTENV_PATH = os.path.join(os.getcwd(), 'configfiles', '.env')
load_dotenv(DOTENV_PATH)


@pytest.fixture(scope='class')
def one_time_set_up(browser):
    context = browser.new_context()
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    env = os.getenv('TEST_ENV')
    if env != "prod":
        url = f"https://live-{env}.acemetrix.com/html/"
    else:
        url = "https://live.acemetrix.com/html/"
    page.goto(url)
    lp = LoginPage(page)
    email = os.getenv("EMAIL")
    password = os.getenv("EMAIL_PASSWORD")
    lp.login(email, password)
    # print(f"here look {sys.argv}")
    lob = test_type(sys.argv)
    lp.check_page_state(lob)
    # page.set_default_timeout(60000)
    # page.set_default_navigation_timeout(60000)
    yield page
    context.tracing.stop(path="results/trace.zip")
    context.close()


@pytest.fixture(scope="session")
def config():
    config = ConfigParser()
    filename = "config.txt"
    config_dir = "../configfiles/"
    relative_filename = config_dir + filename
    current_dir = os.path.dirname(__file__)
    destination_file = os.path.join(current_dir, relative_filename)
    config.read(destination_file)
    return config


def test_type(var):
    for arg in var:
        if "AceLive" in arg:
            # print(f"AceLive found in {arg}")
            return "AceLive"
        elif "AceViva" in arg:
            # print(f"AceViva found in {arg}")
            return "AceViva"
        elif "Short" in arg:
            # print(f"Short found in {arg}")
            return "Short"
        elif "Login" in arg:
            # print(f"Login found in {arg}")
            return "Login"
        elif "Ai" in arg:
            return "Ai"
    raise Exception("Test Type not found.")


@pytest.fixture(scope="session")
def yaml_config():
    def _yaml_config(filename):
        config_dir = "../test_data/"
        relative_filename = config_dir + filename
        current_dir = os.path.dirname(__file__)
        destination_file = os.path.join(current_dir, relative_filename)
        with open(destination_file, 'r') as file:
            return yaml.safe_load(file)

    return _yaml_config


def pytest_collection_modifyitems(session, config, items):
    for item in items:
        for marker in item.iter_markers(name="requirements"):
            requirements = marker.args[0]
            item.user_properties.append(("requirements", requirements))
        for marker in item.iter_markers(name="test_key"):
            test_key = marker.args[0]
            item.user_properties.append(("test_key", test_key))


def pytest_unconfigure(config):
    XRAY_INTEGRATION_TRUE = os.getenv("XRAY_INTEGRATION", "false").lower() == "true"
    if XRAY_INTEGRATION_TRUE:
        CLIENT_ID = os.getenv("CLIENT_ID")
        CLIENT_SECRET = os.getenv("CLIENT_SECRET")
        AUTH_URL = "https://xray.cloud.getxray.app/api/v2/authenticate"

        headers = {"Content-Type": "application/json"}
        payload = {"client_id": CLIENT_ID, "client_secret": CLIENT_SECRET}

        try:
            print(f"Authenticating with Xray Cloud at {AUTH_URL}...")
            response = requests.post(AUTH_URL, headers=headers, data=json.dumps(payload))
            response.raise_for_status()
            auth_token = response.json()
            print("✅ Authentication successful.")
        except requests.exceptions.RequestException as e:
            print(f"❌ Authentication failed: {e}")
            if response is not None:
                print(f"Response status: {response.status_code}")
                print(f"Response content: {response.text}")
            return

        BASE_URL = "https://xray.cloud.getxray.app/api/v2/import/execution/junit"
        XML_FILE_PATH = "results/junit_report.xml"
        params = {"projectKey": "CTC", "testExecKey": "CTC-4457", "testPlanKey": "CTC-4458"}

        try:
            with open(XML_FILE_PATH, 'r', encoding='utf-8') as f:
                xml_content = f.read()
        except FileNotFoundError:
            print(f"ERROR: File not found at path: {XML_FILE_PATH}")
            return

        headers = {
            "Content-Type": "text/xml",
            "Authorization": f"Bearer {auth_token}"
        }

        try:
            print("Sending POST request...")
            response = requests.post(BASE_URL, headers=headers, params=params, data=xml_content, timeout=30)
            print(f"HTTP Status Code: {response.status_code}")
            if response.ok:
                print("✅ Import successful!")
                print(response.json())
            else:
                print("❌ Import failed.")
                print(response.text)
        except requests.exceptions.RequestException as e:
            print(f"❌ Request error: {e}")
    else:
        print("Xray integration is disabled. Skipping test results upload.")