#!/usr/bin/env python
"""Report IANA-zone TLD coverage of mwhois's ``all_server_map``.

Downloads https://data.iana.org/TLD/tlds-alpha-by-domain.txt (stdlib only),
lowercases all names, and reports:
  * TLDs present in IANA but missing from mwhois's ``all_server_map``.
  * TLDs present in mwhois but missing from IANA.

This is a READ-ONLY reporting tool: it never writes to ``src/data/tlds.json``.

The pure ``compare_tlds`` function is factored out so it can be unit-tested
offline without any network access.

Usage:
    python scripts/iana_coverage.py [--top N]
"""

import argparse
import sys
import urllib.request

IANA_URL = 'https://data.iana.org/TLD/tlds-alpha-by-domain.txt'


def parse_iana_data(text):
    """Return the set of lowercased TLD names from IANA's file.

    Comment lines start with '#'.
    """
    names = set()
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        names.add(line.lower())
    return names


def compare_tlds(iana_names, mwhois_names):
    """Return (missing_from_mwhois, missing_from_iana).

    ``iana_names`` and ``mwhois_names`` are iterables of TLD names (expected
    lowercased by the caller).
    """
    iana = set(iana_names)
    mwhois = set(mwhois_names)
    missing_from_mwhois = sorted(iana - mwhois)
    missing_from_iana = sorted(mwhois - iana)
    return missing_from_mwhois, missing_from_iana


def _mwhois_tlds():
    from mwhois.whomap import WhoisServerMap
    return sorted(WhoisServerMap().all_server_map.keys())


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--top', type=int, default=None,
                        help='limit the printed missing-from-mwhois list')
    args = parser.parse_args(argv)

    with urllib.request.urlopen(IANA_URL) as resp:
        iana_names = parse_iana_data(resp.read().decode('utf-8'))

    mwhois_names = _mwhois_tlds()
    missing_from_mwhois, missing_from_iana = compare_tlds(iana_names, mwhois_names)

    print('IANA TLDs        : %d' % len(iana_names))
    print('mwhois TLDs      : %d' % len(mwhois_names))
    print('missing in mwhois: %d' % len(missing_from_mwhois))
    print('missing in IANA  : %d' % len(missing_from_iana))
    print()
    print('TLDs in IANA but missing from mwhois:')
    for name in missing_from_mwhois[:args.top]:
        print('  %s' % name)
    if args.top and len(missing_from_mwhois) > args.top:
        print('  ... (%d more)' % (len(missing_from_mwhois) - args.top))
    print()
    print('TLDs in mwhois but not in IANA (%s):' % ('all' if not args.top else 'showing all'))
    for name in missing_from_iana:
        print('  %s' % name)


if __name__ == '__main__':
    sys.exit(main())