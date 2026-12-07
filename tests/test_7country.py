

import pytest

from pages.country import country

@pytest.mark.smoke
def test_country(page):
    country_obj = country(page)
    country_obj.country_options_clicking()