"""Shared HTTP client helpers.

Consolidates the repeated ``requests.session()`` + header setup pattern
found across dozens of exercise scripts.
"""

import requests

FORM_CONTENT_TYPE = "application/x-www-form-urlencoded; charset=UTF-8"

DEFAULT_HEADERS = {
    "content-type": FORM_CONTENT_TYPE,
}


def create_session(headers=None):
    """Return a ``requests.Session`` with *headers* (defaults to form POST)."""
    session = requests.session()
    session.headers.update(headers or DEFAULT_HEADERS)
    return session


def post_form(url, data, headers=None, session=None):
    """POST *data* as a form and return the ``Response`` object."""
    sess = session or create_session(headers)
    return sess.request("POST", url, data=data)


def get_json(url, headers=None, session=None):
    """GET *url* and return the parsed JSON body."""
    sess = session or create_session(headers)
    resp = sess.request("GET", url)
    return resp.json()


def post_json(url, data, headers=None, session=None):
    """POST *data* as a form and return the parsed JSON body."""
    return post_form(url, data, headers=headers, session=session).json()
