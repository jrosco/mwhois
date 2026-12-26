import mwhois.const as CONST
from mwhois.whosearch import WhoisSearch


def test_whois_multi_search_collects_pairs(fake_socket_factory):
    # .com 'No match for' body => DOMAIN_DEAD for every domain; each connection
    # gets its own fake socket returning the same canned (not-found) bytes.
    fake_socket_factory([b'No match for "example.com".\r\n'])

    m = WhoisSearch(tld='com', wordlist=['doesnotexist', 'example'])
    results = list(m.whois_multi_search())

    assert results == [
        [CONST.DOMAIN_DEAD, 'doesnotexist.com'],
        [CONST.DOMAIN_DEAD, 'example.com'],
    ]