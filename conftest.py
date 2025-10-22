import logging
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from helpers.screenshot_helper import save_full_screenshot
import pytest
import allure
import io
import csv, pathlib, pytest
import traceback
LOG = logging.getLogger(__name__)

def create_chrome_options(headless=False):
    opts = webdriver.ChromeOptions()
    opts.add_argument('--disable-extensions')
    opts.add_argument('--incognito')
    if headless:
        opts.add_argument('--headless=new')
        opts.add_argument('--window-size=1920,1080')
    return opts

@pytest.fixture(scope='function')
def driver(request):
    options = create_chrome_options(headless=False)
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.maximize_window()
    yield driver
    try:
        driver.quit()
    except Exception:
        LOG.exception('Driver quit failed')

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == 'call' and rep.failed:
        driver = item.funcargs.get('driver')
        if driver:
            path = save_full_screenshot(driver, prefix=item.name)
            LOG.info(f'Screenshot for failed test saved: {path}')
            


# pytest-html uses a hook to add extras
def _attach_to_pytest_html(extra, name, content, mime_type):
    try:
        from pytest_html import extras
        if mime_type == "image/png":
            extra.append(extras.image(content, mime_type))
        else:
            extra.append(extras.text(content, name))
    except Exception:
        # pytest-html not installed or different version -> ignore
        pass


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach screenshot + traceback to allure and pytest-html on test failure."""
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        # Try to capture screenshot from a fixture named 'driver' if present
        driver = None
        if "driver" in item.funcargs:
            driver = item.funcargs.get("driver")

        # Attach traceback to Allure and pytest-html
        tb = ""
        try:
            if call.excinfo:
                tb = "".join(traceback.format_exception(call.excinfo.type, call.excinfo.value, call.excinfo.tb))
        except Exception:
            tb = "Traceback unavailable"

        # ALLURE attachment
        try:
            allure.attach(tb, name="traceback", attachment_type=allure.attachment_type.TEXT)
        except Exception:
            pass

        # pytest-html extras list: attach text
        if hasattr(rep, "extra"):
            _attach_to_pytest_html(rep.extra, "traceback", tb, "text/plain")

        # SCREENSHOT (if driver available)
        if driver is not None:
            try:
                png = None
                # webdriver remote or typical selenium
                if hasattr(driver, "get_screenshot_as_png"):
                    png = driver.get_screenshot_as_png()
                elif hasattr(driver, "save_screenshot"):
                    # fallback to saving then reading
                    path = "last_failed.png"
                    driver.save_screenshot(path)
                    with open(path, "rb") as f:
                        png = f.read()

                if png:
                    # Allure
                    try:
                        allure.attach(png, name="screenshot", attachment_type=allure.attachment_type.PNG)
                    except Exception:
                        pass

                    # pytest-html expects base64-encoded image via extras.image, helper handles binary
                    if hasattr(rep, "extra"):
                        _attach_to_pytest_html(rep.extra, "screenshot", png, "image/png")

            except Exception as e:
                # attach error info if screenshot failed
                err = f"Could not capture screenshot: {e}"
                try:
                    allure.attach(err, name="screenshot_error", attachment_type=allure.attachment_type.TEXT)
                except Exception:
                    pass
                if hasattr(rep, "extra"):
                    _attach_to_pytest_html(rep.extra, "screenshot_error", err, "text/plain")



# conftest.py (wherever this file lives)
import csv
from pathlib import Path
import pytest

def _load_products(path: Path):
    with path.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            yield (r["name"].strip(), r["qty"].strip(), int(r["price"].strip()))

def pytest_generate_tests(metafunc):
    fixts = set(metafunc.fixturenames)
    if not {"name", "qty", "price"} & fixts:
        return  # nothing to parametrize

    # <-- This is the key line: project root as pytest sees it
    repo_root = Path(metafunc.config.rootpath)

    csv_path = repo_root / "data" / "products.csv"
    if not csv_path.exists():
        raise FileNotFoundError(
            f"CSV not found at {csv_path}. Expected layout: <project>/data/products.csv"
        )

    data = list(_load_products(csv_path))
    ids = [row[0] for row in data]

    # Flexible: handle various param combos
    if {"name","qty","price"} <= fixts:
        metafunc.parametrize("name,qty,price", data, ids=ids)
    elif {"name","qty"} <= fixts:
        metafunc.parametrize("name,qty", [(n,q) for n,q,_ in data], ids=ids)
    elif {"name","price"} <= fixts:
        metafunc.parametrize("name,price", [(n,p) for n,_,p in data], ids=ids)
    elif "name" in fixts:
        metafunc.parametrize("name", [n for n,_,_ in data], ids=ids)
