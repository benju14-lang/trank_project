

import pytest

from pages.verticals import verticals 



@pytest.mark.smoke
def test_trading (page):
    trading_obj = verticals (page)
    trading_obj.trading_options_clicking()

@pytest.mark.smoke
def test_retail_ecomm (page):
    #page.goto("https://www.tranktechnologies.com/")
    trading_obj = verticals (page)
    trading_obj.retail_ecom_options_clicking()

@pytest.mark.smoke
def test_health (page):
    #page.goto("https://www.tranktechnologies.com/")
    trading_obj = verticals (page)
    trading_obj.health_options_clicking()

@pytest.mark.smoke
def test_fin (page):
    #page.goto("https://www.tranktechnologies.com/")
    trading_obj = verticals (page)
    trading_obj.fin_options_clicking()

@pytest.mark.smoke
def test_custom (page):
    #page.goto("https://www.tranktechnologies.com/")
    trading_obj = verticals (page)
    trading_obj.custom_options_clicking()