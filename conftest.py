from pathlib import Path

from playwright.sync_api import sync_playwright
import pytest
from pytest_html import extras

from config import BASE_URL
@pytest.fixture(scope="session")

def page(request):
    p = sync_playwright().start()
    browser=p.chromium.launch(headless=False)
    context = browser.new_context(ignore_https_errors=True)
    page = context.new_page()

    page.goto(BASE_URL)
    page.wait_for_load_state("load")
    
    
    yield page

    context.close()
    browser.close()
    p.stop()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    extra = getattr(report, "extras", [])

    if report.when == "call" or (
        report.when == "setup" and (report.failed or report.skipped)
    ):
        test_script = Path(str(item.path))
        extra.append(
            extras.text(
                test_script.read_text(encoding="utf-8"),
                name=f"Test script: {test_script.name}",
            )
        )

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")

        if page:
            screenshots_dir = Path("screenshots")
            screenshots_dir.mkdir(exist_ok=True)

            file_name = screenshots_dir / f"{item.name}.png"

            page.screenshot(path=str(file_name))

            extra.append(extras.image(str(file_name)))

    report.extras = extra