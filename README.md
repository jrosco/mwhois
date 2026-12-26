# mwhois

m-whois is a small Python whois search module capable of finding multiple available
domains via a file or list type. It's a good way to search for domains that are
available to buy. (http://jrosco.github.io/mwhois)

## Requirements

* Python >= 3.8
* To use the proxy feature you'll need the PySocks module installed
  (https://pypi.org/project/PySocks/)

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