import re

import pytest
from faker import Faker
from playwright.sync_api import Page, expect


@pytest.mark.plw
def test_homepage_has_playwright_in_title(page: Page):
    page.goto("https://playwright.dev/")

    # Expect a title "to contain" a substring.
    expect(page).to_have_title(re.compile("Playwright"))


@pytest.mark.plw
def test_homepage_the_internet_has_playwright_in_title(page: Page):
    page.goto("https://the-internet.herokuapp.com/form_validation")

    expect(page).to_have_title("The Internet")


@pytest.mark.codegen
def test_example(page: Page) -> None:
    page.goto("https://demo.playwright.dev/todomvc/#/")
    page.get_by_role("textbox", name="What needs to be done?").fill("купить елку на НГ")
    page.get_by_role("textbox", name="What needs to be done?").press("Enter")

    expect(page.get_by_test_id("todo-title")).to_be_visible()
    expect(page.get_by_test_id("todo-title")).to_contain_text("купить елку на НГ")


@pytest.mark.form1
def test_visible_form(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/form_validation")

    content = page.locator('[id="content"]')
    text_title = page.locator("//h3")
    signup = page.locator('[id="signup"]')

    username = page.locator('[id="username"]')
    email = page.locator('[id="email"]')
    age = page.locator('[id="age"]')
    website = page.locator('[id="website"]')
    password = page.locator('[id="password"]')

    submit = page.locator('[type="submit"]')
    terms = page.locator('[id="terms"]')
    result = page.locator('[id="result"]')

    expect(content).to_be_visible()
    expect(text_title).to_be_visible()
    expect(signup).to_be_visible()

    expect(username).to_be_visible()
    expect(email).to_be_visible()
    expect(age).to_be_visible()
    expect(website).to_be_visible()
    expect(text_title).to_be_visible()
    expect(password).to_be_visible()
    expect(submit).to_be_visible()
    submit.highlight()

    expect(terms).to_be_visible()
    expect(result).not_to_be_visible()


@pytest.mark.form2
def test_check_error(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/form_validation")

    content = page.locator('[id="content"]')
    expect(content).to_be_visible()

    username_error = page.locator('[id="username-error"]')

    expect(username_error).to_be_attached()
    expect(username_error).to_be_hidden()

    expect(username_error).to_be_visible()

    expect(username_error).not_to_be_attached()
    expect(username_error).not_to_be_hidden()
    expect(username_error).not_to_be_visible()

    signup = page.locator('[id="signup"]')
    expect(signup).to_have_attribute(name="action", value="/1form_validation")


@pytest.mark.form3
def test_fill_form(page: Page) -> None:
    page.goto("https://the-internet.herokuapp.com/form_validation")

    content = page.locator('[id="content"]')
    expect(content).to_be_visible()

    text_title = page.locator("//h3")
    signup = page.locator('[id="signup"]')

    username = page.locator('[id="username"]')
    email = page.locator('[id="email"]')
    age = page.locator('[id="age"]')
    website = page.locator('[id="website"]')
    password = page.locator('[id="password"]')

    submit = page.locator('[type="submit"]')
    terms = page.locator('[id="terms"]')
    result = page.locator('[id="result"]')

    expect(text_title).to_have_text("Form Validation")

    faker = Faker()
    name = faker.user_name()
    username.fill(name)
    email.fill(faker.email())
    age.fill("19")
    website.fill("https://the-internet.herokuapp.com/")
    password.fill(faker.password())

    terms.check()
    submit.click()

    expect(result).to_be_visible()
    expect(signup).to_be_visible()
    expect(result).to_have_text(f"Account created for {name}")


@pytest.mark.form4
def test_main_page(page: Page):
    page.goto("https://www.saucedemo.com")
    username = page.locator('[id="user-name"]')
    password = page.locator('[id="password"]')
    button = page.locator('[id="login-button"]')

    username.fill("standard_user")
    password.fill("secret_sauce")

    page.wait_for_timeout(500)
    button.click()

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
