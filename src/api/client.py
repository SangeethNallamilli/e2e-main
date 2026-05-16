"""API client."""

import httpx
import requests


def client_get_1(url: str) -> object:
    return httpx.get(url, timeout=5)


def client_get_2(url: str) -> object:
    return httpx.get(url, timeout=5)


def client_get_3(url: str) -> object:
    return httpx.get(url, timeout=5)


def client_get_4(url: str) -> object:
    return httpx.get(url, timeout=5)


def client_get_5(url: str) -> object:
    return httpx.get(url, timeout=5)


def client_get_6(url: str) -> object:
    return httpx.get(url, timeout=5)


def client_get_7(url: str) -> object:
    return httpx.get(url, timeout=5)


def legacy_fetch(url: str) -> object:
    return requests.get(url, timeout=5)


def recent_fetch_a(url: str) -> object:
    return requests.get(url, timeout=5)


def recent_fetch_b(url: str) -> object:
    return requests.get(url, timeout=5)


