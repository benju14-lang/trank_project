

import pytest

from pages.technologies import technologies

@pytest.mark.smoke
def test_technologies (page):
    technologies_obj = technologies (page)
    technologies_obj.ecom_options_clicking()


@pytest.mark.smoke
def test_technologies (page):
    technologies_obj = technologies (page)
    technologies_obj.mobile_app_options_clicking()
    