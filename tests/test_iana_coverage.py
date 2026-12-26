import importlib.util
import os


_SCRIPT = os.path.join(os.path.dirname(__file__), '..', 'scripts', 'iana_coverage.py')


def _load_module():
    spec = importlib.util.spec_from_file_location('iana_coverage', _SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_parse_iana_data_skips_comments_and_lowercases():
    mod = _load_module()
    text = '# Version 2020010100, Last Updated...\nCOM\nnEt\n\nXN--P1AI\n'
    assert mod.parse_iana_data(text) == {'com', 'net', 'xn--p1ai'}


def test_compare_tlds_both_directions():
    mod = _load_module()
    iana = {'com', 'net', 'org', 'io'}
    mwhois = {'com', 'net', 'org', 'coffee'}
    missing_from_mwhois, missing_from_iana = mod.compare_tlds(iana, mwhois)
    assert missing_from_mwhois == ['io']
    assert missing_from_iana == ['coffee']