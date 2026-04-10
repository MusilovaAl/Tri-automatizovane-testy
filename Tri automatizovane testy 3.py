import pytest
from playwright.sync_api import sync_playwright

def nastavit_prohlizec():
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    return p, browser, context, page

def test_nazev_stranky():
    p, browser, context, page = nastavit_prohlizec()
    
    page.goto("https://www.nm.cz/en")
    assert page.title() == "National museum"

    context.close()
    browser.close()
    p.stop()

def test_tlacitko_vystavy():
    p, browser, context, page = nastavit_prohlizec()
    
    page.goto("https://www.nm.cz/en")
    exhibitions_button = page.query_selector("text='Exhibitions'")
    assert exhibitions_button is not None

    context.close()
    browser.close()
    p.stop()

def test_socialni_media_odkazy():
    p, browser, context, page = nastavit_prohlizec()
    
    page.goto("https://www.nm.cz/en")
    social_media_selectors = [
        "a[href*='facebook.com']",
        "a[href*='instagram.com']",
        "a[href*='twitter.com']",
    ]
    
    social_media_links = []
    for selector in social_media_selectors:
        links = page.query_selector_all(selector)
        social_media_links.extend(links)

    assert len(social_media_links) > 0

    for link in social_media_links:
        url = link.get_attribute('href')
        assert url is not None and url.startswith("http")

    context.close()
    browser.close()
    p.stop()