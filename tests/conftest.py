import pytest


class FakeSocket(object):
    """A socket stub that replays canned bytes on recv(), then returns ''."""

    def __init__(self, responses):
        self._responses = list(responses)
        self.sent = []

    def settimeout(self, timeout):
        pass

    def connect(self, address):
        pass

    def send(self, data):
        self.sent.append(data)

    def recv(self, bufsize):
        if self._responses:
            return self._responses.pop(0)
        return b''

    def close(self):
        pass


@pytest.fixture
def fake_socket_factory(monkeypatch):
    """Monkeypatch socket.socket so real network access is never attempted.

    ``responses`` is the sequence of bytes a *single* socket returns; each new
    FakeSocket gets its own copy of the sequence so multi-request flows work.
    """
    import socket

    created = []

    def make(responses):
        def fake_socket(*args, **kwargs):
            s = FakeSocket(responses)
            created.append(s)
            return s

        monkeypatch.setattr(socket, 'socket', fake_socket)
        return created

    return make