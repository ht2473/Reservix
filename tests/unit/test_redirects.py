"""Проверка адресов возврата и языка интерфейса."""

import pytest

from django.conf import settings
from django.http import HttpResponse

from core.redirects import local_path
from core.views import set_language_cookie


@pytest.mark.parametrize("value", [None, "", "relative", "https://example.org/", "//example.org/"])
def test_return_path_requires_site_root(value):
    assert local_path(value) == ""


def test_return_path_preserves_query_and_fragment():
    path = "/en/reserve/?page=2#review"
    assert local_path(path) == path


def test_cookie_uses_only_configured_languages():
    response = set_language_cookie(HttpResponse(), "fr")
    assert settings.LANGUAGE_COOKIE_NAME not in response.cookies
