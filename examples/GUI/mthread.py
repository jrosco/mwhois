#!/usr/bin/env python
"""Background worker thread for the mwhois GUI.

Runs the (network-bound) whois lookups off the wx main thread. UI updates are
pushed through a caller-supplied ``emit`` callback, which the GUI wraps in
``wx.CallAfter`` so all widget mutation happens on the main thread only. This
module is deliberately wx-free so its logic can be exercised headless.

``data`` is:
  * a domain string for ``CONST.SINGLE_TYPE``,
  * a ``(tld, wordlist, output_path)`` tuple for the multi-search types.
"""

import threading

from mwhois.whosearch import WhoisSearch
import mwhois.const as CONST


class WorkerThread(threading.Thread):

    def __init__(self, search_type, data, emit, on_done=None):
        super().__init__()
        self.daemon = True
        self._want_abort = False
        self.type = search_type
        self.data = data
        self.emit = emit          # thread-safe sink for output lines
        self.on_done = on_done    # optional callback, invoked once on finish
        self.start()

    def abort(self):
        self._want_abort = True

    def run(self):
        try:
            if self.type == CONST.SINGLE_TYPE:
                self._run_single(self.data)
            else:
                self._run_multi(self.data)
        finally:
            if self.on_done is not None:
                self.on_done()

    # -- single -------------------------------------------------------------
    def _run_single(self, domain):
        search = WhoisSearch(dname=domain)
        search.whois_search()
        self.emit(search.response())

    # -- multi --------------------------------------------------------------
    def _run_multi(self, data):
        tld, wordlist, output_path = data
        search = WhoisSearch(tld=tld, wordlist=wordlist)

        statuses = {
            CONST.DOMAIN_ALIVE: 'TAKEN',
            CONST.DOMAIN_DEAD: 'AVAILABLE',
            CONST.DOMAIN_SEARCH_EXCEEDED: 'RATE-LIMITED',
            CONST.DOMAIN_STATUS_UNKNOWN: 'UNKNOWN',
        }

        lines = []
        for status, domain in search.whois_multi_search():
            if self._want_abort:
                self.emit('Aborted.\n')
                return
            label = statuses.get(status, 'UNKNOWN')
            self.emit('%s  %s\n' % (domain, label))
            lines.append('%s,%s' % (domain, label))

        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write('\n'.join(lines))
                if lines:
                    f.write('\n')
