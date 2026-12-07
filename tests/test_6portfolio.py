


import pytest

from pages.portfolio import portfolio

@pytest.mark.smoke
def test_portfolio(page):
    portfolio_obj = portfolio(page)
    portfolio_obj.portfolio_view_more_options_clicking()