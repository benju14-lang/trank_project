


import pytest

from pages.contact import contact

@pytest.mark.smoke
def test_contact (page):
    contact_obj = contact (page) 
    contact_obj.form_fill()