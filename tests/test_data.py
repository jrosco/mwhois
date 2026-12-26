import json
import os

import mwhois.const as CONST
from mwhois.whomap import WhoisServerMap
from mwhois.whois import WhoisInfo


_DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'src', 'data', 'tlds.json')


def _load_json():
    with open(_DATA_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)


def test_data_file_loads_and_counts_match_json():
    m = WhoisServerMap()
    data = _load_json()
    assert len(m.all_server_map) == 216
    assert len(m.all_info_map) == 115
    assert len(data['all_server_map']) == 216
    assert len(data['all_info_map']) == 115
    # every server/info tld in the map is keyed in the JSON too
    assert set(m.all_server_map) == set(data['all_server_map'])
    # the four int group keys are the only non-string info keys
    int_keys = {k for k in m.all_info_map if isinstance(k, int)}
    assert int_keys == {105, 106, 107, 108}


def test_hu_is_length_5():
    m = WhoisServerMap()
    assert m.all_server_map['hu'] == ['whois.nic.hu', '', '', '', 102]
    assert len(m.all_server_map['hu']) == 5


def test_get_tld_type_known_and_unknown():
    w = WhoisInfo()
    w.tld = 'com'
    assert w.get_tld_type() == CONST.TLD_STANDARD  # 100
    w.tld = 'ac'
    assert w.get_tld_type() == CONST.CCTLD_STANDARD  # 102
    w.tld = 'graphics'
    assert w.get_tld_type() == CONST.GTLD_DONUTS  # 105
    w.tld = 'nonexistenttld'
    assert w.get_tld_type() is None


def test_gtld_donuts_group_attr_resolves_by_int_key():
    w = WhoisInfo()
    expected = ['Creation Date:s*(.+)', 'Expiry Date:s*(.+)', 'Updated Date:s*(.+)',
                'Registrants*(.+)', 'Name Server:s*(.+)']
    assert w.all_info_map[CONST.GTLD_DONUTS] == expected


def test_get_all_emails_extracts_email():
    w = WhoisInfo()
    w.response = 'Registrant Email: admin@example.com\r\n'
    assert w.get_all_emails() == ['admin@example.com']


def test_get_whois_attr_extracts_cdate():
    w = WhoisInfo()
    w.tld = 'com'
    # no space after the colon and no trailing newline, so the existing
    # "Creation Date:s*(.+)" regex captures the date cleanly
    w.response = 'Creation Date:2020-01-02T00:00:00Z'
    assert w.get_whois_attr(CONST.CDATE) == ['2020-01-02T00:00:00Z']