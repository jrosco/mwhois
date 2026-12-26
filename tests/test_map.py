from mwhois.whomap import WhoisServerMap


def test_map_exposes_expected_maps():
    m = WhoisServerMap()
    assert hasattr(m, 'all_server_map')
    assert hasattr(m, 'all_info_map')


def test_com_first_server():
    m = WhoisServerMap()
    assert m.all_server_map['com'][0] == 'whois.verisign-grs.com'


def test_all_server_map_values_have_length_5():
    m = WhoisServerMap()
    for tld, value in m.all_server_map.items():
        assert len(value) == 5, 'tld %r has length %d' % (tld, len(value))