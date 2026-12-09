import pytest
from playwright.sync_api import Page, expect

URL = "https://playwright.dev/python/"


@pytest.mark.e2e
def test_e2e_example(page: Page):
    page.goto(URL)
    button_get_started = page.locator(".getStarted_Sjon")

    button_get_started.click()

    expect(page).to_have_url("https://playwright.dev/python/docs/intro")
    expect(page).to_have_title("Installation | Playwright Python")
    expect(page.locator("#introduction")).to_be_visible()
