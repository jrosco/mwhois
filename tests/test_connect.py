from mwhois.whoconnect import WhoisServerConnection
from mwhois.whois import WhoisInfo


def test_connection_populates_response(fake_socket_factory):
    fake_socket_factory([b'canned whois response\r\n'])

    whoinfo = WhoisInfo()
    whoinfo.domain = 'example.com'
    whoinfo.whoisserver = 'whois.verisign-grs.com'

    conn = WhoisServerConnection(whoinfo)
    conn.connection()

    assert whoinfo.response == 'canned whois response\r\n'