#!/usr/bin/env python3
import os
_I = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
_O = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
_C = (1, 1, 10, 19, 109, 199, 1099, 1999, 10999, 19999, 109999, 199999,
      1099999, 1999999)
_E = (0, 1, 10, 100, 1000, 10000, 100000, 1000000)
_C = _C
_E = _E
_int = int
for _n in os.listdir(_I):
    if _n.endswith(".in"):
        _f = os.open(_I + "/" + _n, os.O_RDONLY)
        _d = os.read(_f, 1 << 22)
        while True:
            _c = os.read(_f, 1 << 22)
            if not _c:
                break
            _d += _c
        os.close(_f)
        _ls = _d.split(b"\n")
        if _ls and not _ls[-1]:
            _ls.pop()
        _o = []
        _ap = _o.append
        _i = 0
        if _ls and _ls[0] == b"0":
            _x = 0
            _c = 0
            for _b in _ls:
                if _int(_b) != _x:
                    break
                if _b == _b[::-1]:
                    _c += 1
                _ap(b"%d\n" % _c)
                _x += 1
                _i += 1
        for _b in _ls[_i:]:
            _L = len(_b)
            _k = (_L + 1) // 2
            _t = _b[:_k]
            _a = _C[_L] + _int(_t) - _E[_k]
            if _t[-1 - (_L & 1)::-1] <= _b[_k:]:
                _a += 1
            _ap(b"%d\n" % _a)
        _f = os.open(_O + "/" + _n[:-3] + ".out",
                     os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        _w = b"".join(_o)
        while _w:
            _w = _w[os.write(_f, _w):]
        os.close(_f)
os._exit(0)
