

import pytest

from pages.socialmedia import socialmedia

@pytest.mark.smoke
def test_socialmedia(page):
    socialmedia_obj = socialmedia(page)
    socialmedia_obj.socialmediapageclick()