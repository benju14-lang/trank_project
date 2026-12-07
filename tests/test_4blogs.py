


import pytest

from pages.blogs import blogs

@pytest.mark.smoke
def test_blogs(page):
    blogs_obj = blogs(page)
    blogs_obj.categorie_options_clicking()