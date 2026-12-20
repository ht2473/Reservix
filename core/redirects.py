"""Проверка внутренних адресов возврата."""

from django.utils.http import url_has_allowed_host_and_scheme


def local_path(value: str | None) -> str:
    """Принимает только путь от корня сайта с необязательными параметрами."""
    if not value or not value.startswith("/") or value.startswith("//"):
        return ""
    if "\\" in value or any(ord(char) < 32 for char in value):
        return ""
    if not url_has_allowed_host_and_scheme(value, allowed_hosts=set()):
        return ""
    return value
