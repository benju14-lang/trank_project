



import pytest

from pages.about import about

@pytest.mark.smoke
def test_about(page):
    about_obj = about(page)
    about_obj.about_options_clicking()