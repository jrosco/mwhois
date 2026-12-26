# mwhois

m-whois is a small Python whois search module capable of finding multiple available
domains via a file or list type. It's a good way to search for domains that are
available to buy. (http://jrosco.github.io/mwhois)

## Requirements

* Python >= 3.8
* To use the proxy feature you'll need the PySocks module installed
  (https://pypi.org/project/PySocks/)

## TLD data

The whois server/attribute maps and the email regex live in
`src/data/tlds.json` and are loaded at import time by `mwhois.whomap`
(no hard-coded data in Python). To report mwhois's coverage of the current
IANA root-zone TLD list:

```bash
python scripts/iana_coverage.py --top 20
```

## Install

```bash
pip install -e .
```

## Usage

```python
# Get the whois server url by providing a domain name
from mwhois.whois import WhoisInfo

w = WhoisInfo()
w.domain = "on.net"
print(w.get_whois_server())

# Single domain search
from mwhois.whosearch import WhoisSearch

s = WhoisSearch(dname='github.com', debug=False)
s.whois_search()
print(s.response())

# Search for multiple domains
from mwhois.whosearch import WhoisSearch

domain_list = ['google', 'doesnotexist123', 'yahoo']
m = WhoisSearch(tld='org', wordlist=domain_list, deadonly=False)
for status, domain in m.whois_multi_search():
    print('%s -> %s' % (domain, status))
```