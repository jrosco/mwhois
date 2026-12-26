#!/usr/bin/env python

import json
import os

import mwhois.const as CONST

# domain whois server info found at http://www.iana.org/domains/root/db
# gtld launch dates http://www.sedo.com/us/new-gtlds/gtld-launch-dates/
# Wiki with info about domain names tld's https://wiki.rrpproxy.net/Main_Page

"""The TLD server/info maps and the email regex live in src/data/tlds.json.

This module exists to load that data (relative to this file so it works both
editable and after a wheel install) and expose it through the exact same
``WhoisServerMap`` API that the rest of mwhois depends on:

* ``self.list_of_emails`` -- regex used to extract emails from a whois response.
* ``self.all_server_map`` -- tld -> [primary, secondary, not_found, exceeded,
  tld_type_int].
* ``self.all_info_map`` -- tld -> [cdate, edate, update, registrant, nameserver]
  regexes, keyed by string tld *and* by the four gTLD group ints
  (105/106/107/108).

In the JSON, ``tld_type`` is a human-readable string (e.g. ``"cctld"``,
``"gtld_donuts"``) that is resolved back to the matching ``mwhois.const`` int
here. The four gTLD group entries of ``all_info_map`` are keyed by name in the
JSON and re-keyed to their int constants here so
``all_info_map[CONST.GTLD_DONUTS]`` etc. keep resolving.
"""

_DATA_PATH = os.path.join(os.path.dirname(__file__), 'data', 'tlds.json')

# tld_type name -> mwhois.const int (single source of truth for decoding the
# human-readable tld_type strings stored in tlds.json).
TLD_TYPE_NAME_TO_INT = {
    'tld': CONST.TLD_STANDARD,
    'cctld': CONST.CCTLD_STANDARD,
    'stld': CONST.STLD_STANDARD,
    'gtld': CONST.GTLD_STANDARD,
    'gtld_donuts': CONST.GTLD_DONUTS,
    'gtld_united': CONST.GTLD_UNITED,
    'gtld_unireg': CONST.GTLD_UNIREG,
    'gtld_rightside': CONST.GTLD_RIGHTSIDE,
}

# The four gTLD group entries of all_info_map are stored under these string
# names in the JSON and inserted under their CONST int keys on load.
GROUP_NAME_TO_INT = {
    'gtld_donuts': CONST.GTLD_DONUTS,
    'gtld_united': CONST.GTLD_UNITED,
    'gtld_unireg': CONST.GTLD_UNIREG,
    'gtld_rightside': CONST.GTLD_RIGHTSIDE,
}


def _load_data():
    with open(_DATA_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)


# Load the JSON exactly once at import time.
_DATA = _load_data()

_EMAIL_REGEX = _DATA['email_regex']

_ALL_SERVER_MAP = {}
for _tld, _value in _DATA['all_server_map'].items():
    _ALL_SERVER_MAP[_tld] = [
        _value[0],
        _value[1],
        _value[2],
        _value[3],
        TLD_TYPE_NAME_TO_INT[_value[4]],
    ]

_ALL_INFO_MAP = {}
for _key, _value in _DATA['all_info_map'].items():
    if _key in GROUP_NAME_TO_INT:
        _ALL_INFO_MAP[GROUP_NAME_TO_INT[_key]] = list(_value)
    else:
        _ALL_INFO_MAP[_key] = list(_value)


class WhoisServerMap(object):

    def __init__(self):
        # Per-instance copies so callers can't mutate the shared data.
        self.list_of_emails = _EMAIL_REGEX
        self.all_server_map = dict(_ALL_SERVER_MAP)
        self.all_info_map = dict(_ALL_INFO_MAP)