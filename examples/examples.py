"""Runnable examples for mwhois 1.0.0.

Each section is independent -- uncomment/run the one you need, or run this
file as-is from the repo root to exercise the multi-search path against a
small list (a real but short whois query, spaced out to be polite).

Single-search and file-wordlist examples touch the live whois servers, so
they are shown as commented snippets rather than run on import.
"""

import mwhois.const as CONST
from mwhois.whois import WhoisInfo
from mwhois.whosearch import WhoisSearch


def lookup_available_example():
    """Search a wordlist (or list) and print status for each domain."""
    # A file path works too: wordlist='files/wordlist-sample'
    words = ['doesnotexist123', 'google']

    m = WhoisSearch(tld='com', wordlist=words, deadonly=False, time_to_sleep=1)

    for status, domain in m.whois_multi_search():
        if status == CONST.DOMAIN_ALIVE:
            print('%-32s %s' % (domain, 'TAKEN'))
        elif status == CONST.DOMAIN_DEAD:
            print('%-32s %s' % (domain, 'AVAILABLE'))
        elif status == CONST.DOMAIN_SEARCH_EXCEEDED:
            print('%-32s %s' % (domain, 'RATE-LIMITED (try again later)'))
        else:
            print('%-32s %s' % (domain, 'UNKNOWN'))


# --- Sketches (not run on import) -------------------------------------------

# """Look up whois server host for a domain (no network)."""
# w = WhoisInfo()
# w.domain = 'example.com'
# print(w.get_whois_server())


# """Single-domain search (network)."""
# s = WhoisSearch(dname='example.com', debug=False)
# s.whois_search()
# print(s.response())
# print(s.creation_date())
# print(s.expiry_date())
# print(s.nameservers())


# """Multi-domain search from a file (network)."""
# m = WhoisSearch(tld='com', wordlist='files/wordlist-sample', deadonly=True)
# for status, domain in m.whois_multi_search():
#     # deadonly=True shows only available domains
#     print(domain)


if __name__ == '__main__':
    lookup_available_example()
