from playwright.sync_api import Page, expect

URL = "https://playwright.dev/python/docs/intro"


def test_ui_example(page: Page):
    navbar = ".theme-layout-navbar-left"
    hero_title = ".hero__title"
    crossbrowser = ".crossBrowser_o5jx"
    logo_section = ".logosSection_gMWS"
    footer = ".theme-layout-footer"

    navbar1 = ".theme-layout-navbar-left1"
    hero_title1 = ".hero__title1"
    crossbrowser1 = ".crossBrowser_o5jx1"
    logo_section1 = ".logosSection_gMWS1"
    footer1 = ".theme-layout-footer1"

    page.goto(URL)

    expect(page.locator(navbar)).to_be_visible()
    expect(page.locator(hero_title)).to_be_visible()
    expect(page.locator(logo_section)).to_be_visible()
    expect(page.locator(footer)).to_be_visible()
    expect(page.locator(crossbrowser)).to_be_visible()

    expect(page.locator(navbar1)).not_to_be_visible()
    expect(page.locator(hero_title1)).not_to_be_visible()
    expect(page.locator(logo_section1)).not_to_be_visible()
    expect(page.locator(footer1)).not_to_be_visible()
    expect(page.locator(crossbrowser1)).not_to_be_visible()
