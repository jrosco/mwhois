from mwhois.util import MWhoisUtil


def test_get_formatted_date():
    # parser_date('%d-%b-%Y') yields tm_year=2000, tm_mon=1, tm_mday=2 and
    # get_formatted_date does no zero-padding, so the real output is '2000-1-2'.
    assert MWhoisUtil.get_formatted_date('02-jan-2000') == '2000-1-2'