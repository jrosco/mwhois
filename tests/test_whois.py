import mwhois.const as CONST
from mwhois.whois import WhoisInfo


def test_get_domain_tld():
    w = WhoisInfo()
    w.domain = 'google.com'
    assert w.get_domain_tld() == 'com'


def test_is_domain_alive_dead():
    w = WhoisInfo()
    w.tld = 'com'
    w.response = 'No match for "example.com".\r\n'
    assert w.is_domain_alive() == CONST.DOMAIN_DEAD


def test_is_domain_alive_alive():
    w = WhoisInfo()
    w.tld = 'com'
    w.response = 'Domain Name: EXAMPLE.COM\r\nRegistrar: EXAMPLE REGISTRAR LLC\r\n'
    assert w.is_domain_alive() == CONST.DOMAIN_ALIVE


def test_is_domain_alive_unknown():
    w = WhoisInfo()
    w.tld = 'com'
    w.response = ''
    assert w.is_domain_alive() == CONST.DOMAIN_STATUS_UNKNOWN