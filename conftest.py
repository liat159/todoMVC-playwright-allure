import pytest
import allure
from playwright.sync_api import sync_playwright
from utils.config_reader import read_config


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach screenshot to Allure report on test failure"""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            screenshot = page.screenshot()
            allure.attach(
                screenshot,
                name="Failure Screenshot",
                attachment_type=allure.attachment_type.PNG
            )


@pytest.fixture(scope='session')
def config():
    """Load config.json once per session"""
    return read_config()


@pytest.fixture
def browser(config, request):
    """Start Playwright browser based on config and yield page object"""
    browser_name = config['browser'].lower()
    playwright = sync_playwright().start()

    if browser_name == "chrome":
        browser_instance = playwright.chromium.launch(headless=False)
    elif browser_name == "firefox":
        browser_instance = playwright.firefox.launch(headless=False)
    elif browser_name == "edge":
        browser_instance = playwright.chromium.launch(channel="msedge", headless=False)
    else:
        playwright.stop()
        raise ValueError(f"Unsupported browser: {browser_name}")

    context = browser_instance.new_context()
    page = context.new_page()

    # implicit wait equivalent: set default timeout
    page.set_default_timeout(config.get('implicit_wait', 5000) * 1000)  # milliseconds

    yield page  # this is what the tests will receive

    context.close()
    browser_instance.close()
    playwright.stop()
