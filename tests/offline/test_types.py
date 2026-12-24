from pycomm3 import STRING2, n_bytes
from pycomm3.custom_types import ModuleIdentityObject
from io import BytesIO


PLC_INFOS = [
    {'vendor': 'Rockwell Automation/Allen-Bradley',
     'product_type': 'Limit Switch',
     'product_code': 0x03,
     'revision': {'major': 12, 'minor': 34},
     'status': b'\x01\x02',
     'serial': 'c00fa09b',
     'product_name': 'Test-Product-1'},


]


def test_info_encode_decode():
    encoded = ModuleIdentityObject.encode(PLC_INFOS[0])
    assert encoded
    decoded = ModuleIdentityObject.decode(encoded)
    assert decoded == PLC_INFOS[0]


def test_n_bytes():
    assert n_bytes(10).encode(b'1234567890') == b'1234567890'
    assert n_bytes(10).decode(b'1234567890') == b'1234567890'
    assert n_bytes(1).encode(b'1234567890') == b'1'
    assert n_bytes(1).decode(b'1234567890') == b'1'

    stream = BytesIO(b'1234567890')
    assert n_bytes(4).decode(stream) == b'1234'
    assert stream.read() == b'567890'

    stream.seek(0)
    assert n_bytes(-1).decode(stream) == b'1234567890'
    assert not stream.read()


# TODO: a whole lot of tests

def test_string2_encode_decode():
    encoded = b'\x04\x00a\x00b\x00c\x00d\x00'
    assert STRING2.encode('abcd') == encoded
    assert STRING2.decode(encoded) == 'abcd'
    assert STRING2.decode(STRING2.encode('')) == ''
    assert STRING2.decode(STRING2.encode('a\U0001f600')) == 'a\U0001f600'

    stream = BytesIO(encoded + b'rest')
    assert STRING2.decode(stream) == 'abcd'
    assert stream.read() == b'rest'
