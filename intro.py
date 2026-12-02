import math
import os
import sys
import time
print('TITANSERVICE', flush=True)
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
import numpy as np
import pygame
_v06e, _v018 = (960, 760)
_v00b = 10
_v00c = 30
_v008 = 12.0
_v02a = 'merry christmas '
_v06c = 'decorate()'
_v044 = '.:;=+*xo%#&@'
_v010 = '01<>{}[]#$%&*+=?!ABXZ'
_v000 = (0, 0, 0)
_v04c = 215
_v005 = _v018 * 0.45
_v003 = 5.0
_v041 = 0.15
_v01c = np.array([-0.55, 0.55, 0.8])
_v014, _v035, _v01d, _v058, _v001 = (1.3, 3.9, 4.6, 5.7, 7.9)
_v046 = '--record' in sys.argv
_v037 = 'frames'
if _v046:
    os.makedirs(_v037, exist_ok=True)
pygame.init()
_v0da = pygame.display.set_mode((_v06e, _v018))
pygame.display.set_caption('tree.py')
_v09c = pygame.font.SysFont('consolas,menlo,dejavusansmono,liberationmono,couriernew', _v00b, bold=True)
_v08a, _v083 = _v09c.size('M')
_v004, _v047 = (_v06e // _v08a, _v018 // _v083)
_v045 = np.array(list(_v044))
_v01b = np.array([_v07e for _v07e in _v02a if _v07e != ' '])
_v02b = np.array([[_v02a[(_v0cc * _v004 + _v07e) % len(_v02a)] for _v07e in range(_v004)] for _v0cc in range(_v047)])
_v01e = np.array(['o', '*'])
_v04e = np.array([["'", '.'], ["'", '.'], ["'", '.'], ['*', '*']])
_v0d1 = np.random.default_rng(11)
_v04d = 0.12 + _v0d1.random((_v047, _v004)) * 0.5

def _v0e4(_v072, _v074, _v0f5):
    _v0ad = np.clip((_v0f5 - _v072) / (_v074 - _v072), 0.0, 1.0)
    return _v0ad * _v0ad * (3 - 2 * _v0ad)

def _v075(_v0f5):
    _v0f5 = min(max(_v0f5, 0.0), 1.0) - 1
    return 1 + 2.9 * _v0f5 ** 3 + 1.9 * _v0f5 ** 2

def _v0be(p):
    _v0b8 = np.cross(np.gradient(p, axis=0), np.gradient(p, axis=1))
    return (_v0b8 / (np.linalg.norm(_v0b8, axis=-1, keepdims=True) + 1e-09)).reshape(-1, 3)

def _v0e0(_v0c0, _v0c1):
    _v072 = np.linspace(0.15, math.pi - 0.15, _v0c0)[:, None]
    _v074 = np.linspace(0, 2 * math.pi, _v0c1, endpoint=False)[None, :]
    _v0d7 = np.stack(np.broadcast_arrays(np.sin(_v072) * np.cos(_v074), np.cos(_v072), np.sin(_v072) * np.sin(_v074)), -1)
    return _v0d7.reshape(-1, 3)
_v060 = [(0.02, -1.02, 0.98, 16), (0.34, -0.62, 0.8, 14), (0.6, -0.24, 0.62, 12), (0.83, 0.14, 0.44, 10), (1.02, 0.5, 0.26, 8)]
_v061 = [_v014 + 0.25 + 0.42 * _v0a9 for _v0a9 in range(len(_v060))]
_v06b = 44
_v015 = np.array([[0.02, 0.16, 0.07], [0.05, 0.36, 0.13], [0.12, 0.62, 0.24], [0.4, 0.86, 0.42]])

def _v0eb(_v0a9, _v0e7):
    return float(_v0e4(_v061[_v0a9], _v061[_v0a9] + 1.1, _v0e7))

def _v0ec(_v0a9, u, v, _v0c4):
    _v0f7, _v0f9, _v043, _v0b9 = _v060[_v0a9]
    _v0d8 = 0.84 + 0.16 * np.abs(np.cos(v * _v0b9 / 2))
    _v0cc = _v043 * u * _v0d8 * (0.1 + 0.9 * _v0c4)
    _v0f6 = _v0f7 + (_v0f9 - _v0f7) * u * (0.45 + 0.55 * _v0c4) + 0.03 * u * u * np.cos(v * _v0b9) - 0.16 * u ** 4 * _v0c4
    _v072 = v + (1 - _v0c4) * 1.6 * (1 if _v0a9 % 2 else -1)
    return (np.stack(np.broadcast_arrays(_v0cc * np.cos(_v072), _v0f6, _v0cc * np.sin(_v072)), -1), _v072)
_v05f = []
for _v0a9, (_v0f7, _v0f9, _v043, _v0b9) in enumerate(_v060):
    _v0f0 = int(90 + 230 * _v043)
    u = np.linspace(0.02, 1, _v06b)[:, None]
    v = np.linspace(0, 2 * math.pi, _v0f0, endpoint=False)[None, :]
    cu = u * np.ones_like(v)
    _v0d0 = np.cos(v * _v0b9) * np.ones_like(u)
    _v0d7 = np.clip(cu * 1.1, 0, 1) * (len(_v015) - 1)
    _v0ad = np.minimum(_v0d7.astype(int), len(_v015) - 2)
    _v097 = (_v0d7 - _v0ad)[..., None]
    col = _v015[_v0ad] * (1 - _v097) + _v015[_v0ad + 1] * _v097
    col = col * (0.72 + 0.14 * (_v0d0 + 1))[..., None] * (0.88 + 0.12 * np.sin(v * _v0b9 * 3 + u * 23) * np.cos(u * 41 - v * _v0b9 * 1.5))[..., None]
    _v09e = (_v0e4(0.8, 0.95, cu) * _v0e4(0.45, 0.8, _v0d0) * 0.6)[..., None]
    col = col * (1 - _v09e) + np.array([0.85, 0.93, 1.0]) * _v09e
    _v0b8 = cu.size
    _v05f.append(dict(u=u, v=v, cu=cu.reshape(-1), col=col.reshape(-1, 3), ao=(0.12 + 0.88 * cu ** 1.3).reshape(-1), pid=_v0d1.integers(0, 10000, _v0b8), jit=_v0d1.normal(size=(_v0b8, 3))))
_v064, _v068 = (24, 60)
_v0f2 = np.linspace(-1.27, -0.85, _v064)[:, None]
_v0e8 = np.linspace(0, 2 * math.pi, _v068, endpoint=False)[None, :]
_v065 = np.stack(np.broadcast_arrays(0.11 * np.cos(_v0e8), _v0f2, 0.11 * np.sin(_v0e8)), -1)
_v067 = np.stack(np.broadcast_arrays(np.cos(_v0e8), 0 * _v0f2, np.sin(_v0e8)), -1).reshape(-1, 3)
_v066 = (np.array([0.5, 0.28, 0.12]) * (0.6 + 0.4 * np.abs(np.sin(_v0e8 * 9 + _v0f2 * 4)))[..., None] * np.ones((_v064, _v068, 1))).reshape(-1, 3)
_v033 = _v064 * _v068
_v06a, _v069 = (_v0d1.integers(0, 10000, _v033), _v0d1.normal(size=(_v033, 3)))
_v02c = 5000
_v0a5 = 0.95 * np.sqrt(_v0d1.random(_v02c)) ** 0.8
_v0a0 = _v0d1.random(_v02c) * 2 * math.pi
_v011 = np.stack([_v0a5 * np.cos(_v0a0), -1.27 + 0.015 * _v0d1.normal(size=_v02c), _v0a5 * np.sin(_v0a0)], -1)
_v013 = np.tile([0.0, 1.0, 0.0], (_v02c, 1))
_v012 = np.array([0.62, 0.72, 0.92]) * (0.45 + 0.55 * np.clip((_v0a5 - 0.12) / 0.6, 0, 1))[:, None] * (0.8 + 0.2 * _v0d1.random(_v02c))[:, None]
_v017, _v016 = (_v0d1.integers(0, 10000, _v02c), _v0d1.normal(size=(_v02c, 3)))
_v034 = np.array([[0.95, 0.08, 0.12], [1.0, 0.7, 0.18], [0.15, 0.4, 1.0], [0.85, 0.88, 0.95], [0.8, 0.15, 0.75]])
_v02f = 30
_v03d = _v0d1.choice(len(_v060), _v02f, p=np.array([_v0e7[2] for _v0e7 in _v060]) / sum((_v0e7[2] for _v0e7 in _v060)))
_v03e = _v0d1.uniform(0.62, 0.92, _v02f)
_v03f = _v0d1.random(_v02f) * 2 * math.pi
_v03c = (0.045 + 0.015 * _v0d1.random(_v02f)) * (0.65 + 0.35 * np.array([_v060[_v0ad][2] for _v0ad in _v03d]))
_v03b = np.maximum(_v035 + 0.8 * _v0d1.random(_v02f), np.array([_v061[_v0ad] + 0.9 for _v0ad in _v03d]))
_v038 = _v034[_v0d1.integers(0, len(_v034), _v02f)]
_v036 = _v0e0(12, 18)
_v030 = len(_v036)
_v03a, _v039 = (_v0d1.integers(0, 10000, _v02f * _v030), _v0d1.normal(size=(_v02f * _v030, 3)))
_v020 = np.array([[1.0, 0.78, 0.3], [1.0, 0.18, 0.12], [0.25, 1.0, 0.45], [0.35, 0.6, 1.0], [1.0, 0.35, 0.85]])
_v026, _v027, _v028 = ([], [], [])
for _v0a9, (_v0f7, _v0f9, _v043, _v0b9) in enumerate(_v060):
    _v0bd = int(round(26 * _v043))
    _v0d7 = np.linspace(0, 1, _v0bd, endpoint=False)
    _v026 += [_v0a9] * _v0bd
    _v027 += list(0.95 - 0.45 * _v0d7)
    _v028 += list(1.3 * _v0a9 + _v0d7 * 2 * math.pi * 1.15)
_v026, _v027, _v028 = (np.array(_v026), np.array(_v027), np.array(_v028))
_v02d = len(_v026)
_v024 = _v01d + 1.1 * np.arange(_v02d) / _v02d
_v022 = _v020[np.arange(_v02d) % len(_v020)]
_v021 = _v0e0(5, 7)
_v02e = len(_v021)
_v025, _v023 = (_v0d1.integers(0, 10000, _v02d * _v02e), _v0d1.normal(size=(_v02d * _v02e, 3)))
_v04f, _v050 = (26, 260)
_v0e6 = np.linspace(0, 2 * math.pi, _v050)
_v0ef = np.abs(_v0e6 * 5 / (2 * math.pi) % 1 - 0.5) * 2
_v0e2 = 0.42 + 0.58 * _v0ef
_v0e3 = np.linspace(0, 1, _v04f)[:, None]
_v05a = [np.stack(np.broadcast_arrays(_v0e3 * _v0e2 * np.sin(_v0e6), _v0e3 * _v0e2 * np.cos(_v0e6), _v0db * 0.32 * (1 - _v0e3)), -1) for _v0db in (-1, 1)]
_v05c = np.concatenate([p.reshape(-1, 3) for p in _v05a])
_v05b = np.concatenate([_v0be(p) for p in _v05a])
_v032 = len(_v05c)
_v059 = np.array([1.0, 0.8, 0.28]) * (0.75 + 0.25 * (np.ones((2, _v04f, _v050)) * _v0ef)).reshape(-1)[:, None]
_v05e, _v05d = (_v0d1.integers(0, 10000, _v032), _v0d1.normal(size=(_v032, 3)))
_v031 = 900
_v055 = _v0d1.uniform(-2.2, 2.2, _v031)
_v057 = _v0d1.uniform(-1.6, 1.4, _v031)
_v056 = _v0d1.uniform(0, 3.4, _v031)
_v054 = _v0d1.uniform(0.22, 0.42, _v031)
_v052 = _v0d1.random(_v031) * 2 * math.pi
_v053 = _v0d1.integers(0, 10000, _v031)
_v051 = np.array([0.75, 0.85, 1.0]) * (0.35 + 0.25 * _v0d1.random(_v031))[:, None]

def _v0d3(_v0f8, _v0c9, _v0d2):
    _v07e, _v0d7 = (math.cos(_v0f8), math.sin(_v0f8))
    _v04a = np.array([[_v07e, 0, _v0d7], [0, 1, 0], [-_v0d7, 0, _v07e]])
    _v07e, _v0d7 = (math.cos(_v0c9), math.sin(_v0c9))
    _v049 = np.array([[1, 0, 0], [0, _v07e, -_v0d7], [0, _v0d7, _v07e]])
    _v07e, _v0d7 = (math.cos(_v0d2), math.sin(_v0d2))
    _v04b = np.array([[_v07e, -_v0d7, 0], [_v0d7, _v07e, 0], [0, 0, 1]])
    return _v04b @ _v049 @ _v04a
_v01f = _v01c / np.linalg.norm(_v01c)
_v06d = np.array([0.0, 0.0, 1.0])
_v019 = (_v01f + _v06d) / np.linalg.norm(_v01f + _v06d)
_v06f = np.array([0.9, 0.5, 0.35])

def _v0d9(_v0e7):
    _v0c8 = []
    _v043 = _v0d3(-0.5 + 0.55 * _v0e7, _v041, 0)

    def _v073(_v0b3, _v0bf, col, ao, pid, jit, fade=1.0, glow=0.0, kind=0):
        _v0b8 = len(_v0b3)
        _v0ca = _v0b3 @ _v043.T
        _v0e9 = np.maximum(0.0, _v0e7 - (_v001 + 0.55 * np.clip((1.3 - _v0b3[:, 1]) / 2.6, 0, 1)))
        _v07b = np.maximum(0.0, _v0e9 - 0.1)
        _v0ca = _v0ca + _v06f * (_v0e9 ** 2)[:, None] * 1.4 + jit * (_v07b ** 1.4 * 0.5)[:, None]
        _v0ae = (_v07b == 0) | (pid % 4 == 0)
        fade = np.clip(1 - _v0e9 / 0.95, 0, 1) * _v0ae * fade
        _v0c8.append((_v0ca, _v0bf @ _v043.T, col, np.broadcast_to(ao, _v0b8), fade, _v07b > 0, pid, np.broadcast_to(glow, _v0b8), np.full(_v0b8, kind)))
    if _v0e7 > _v014 - 0.4:
        _v073(_v011, _v013, _v012, 0.55, _v017, _v016, fade=(_v0a5 < 1.0 * float(_v0e4(_v014 - 0.4, _v014 + 0.5, _v0e7))) * (1 - _v0e4(0.6, 0.95, _v0a5)), kind=3)
    if _v0e7 > _v014:
        _v0a8 = float(_v0e4(_v014, _v014 + 0.5, _v0e7))
        p = _v065.copy()
        p[..., 1] = -1.27 + (p[..., 1] + 1.27) * _v0a8
        _v073(p.reshape(-1, 3), _v067, _v066, 0.7, _v06a, _v069)
    _v0c5 = [_v0eb(_v0a9, _v0e7) for _v0a9 in range(len(_v060))]
    for _v0a9, _v09f in enumerate(_v05f):
        if _v0e7 > _v061[_v0a9]:
            if _v0c5[_v0a9] < 1 or 'open' not in _v09f:
                p, _v071 = _v0ec(_v0a9, _v09f['u'], _v09f['v'], _v0c5[_v0a9])
                fade = np.clip((0.08 + 1.05 * _v0c5[_v0a9] - _v09f['cu']) / 0.08, 0, 1)
                _v07d = (p.reshape(-1, 3), _v0be(p), fade)
                if _v0c5[_v0a9] < 1:
                    _v09f.pop('open', None)
                    _v073(*_v07d[:2], _v09f['col'], _v09f['ao'], _v09f['pid'], _v09f['jit'], fade=_v07d[2])
                    continue
                _v09f['open'] = _v07d
            p, _v0b8, fade = _v09f['open']
            _v073(p, _v0b8, _v09f['col'], _v09f['ao'], _v09f['pid'], _v09f['jit'], fade=fade)
    _v0c3 = _v0e7 > _v03b
    if _v0c3.any():
        _v040, _v002, _v00f = ([], [], [])
        for _v0ad in np.nonzero(_v0c3)[0]:
            _v07e, _v072 = _v0ec(_v03d[_v0ad], _v03e[_v0ad], _v03f[_v0ad], _v0c5[_v03d[_v0ad]])
            _v0c7 = np.array([math.cos(_v072), 0.0, math.sin(_v072)])
            _v082 = _v07e + _v0c7 * 0.03 - np.array([0, _v03c[_v0ad] * 0.5, 0])
            _v040.append(_v082 + _v036 * _v03c[_v0ad] * _v075((_v0e7 - _v03b[_v0ad]) / 0.45))
            _v002.append(np.tile(_v038[_v0ad], (_v030, 1)))
            _v00f.append(np.full(_v030, 0.7 * math.exp(-((_v0e7 - _v03b[_v0ad] - 0.1) / 0.15) ** 2)))
        _v0ab = np.concatenate([np.arange(_v0ad * _v030, (_v0ad + 1) * _v030) for _v0ad in np.nonzero(_v0c3)[0]])
        _v073(np.concatenate(_v040), np.tile(_v036, (len(_v040), 1)), np.concatenate(_v002), 1.0, _v03a[_v0ab], _v039[_v0ab], glow=np.concatenate(_v00f))
    if _v0e7 > _v01d:
        _v040, _v002, _v00f = ([], [], [])
        for _v0ad in range(_v02d):
            _v07e, _v072 = _v0ec(_v026[_v0ad], _v027[_v0ad], _v028[_v0ad], _v0c5[_v026[_v0ad]])
            _v0c7 = np.array([math.cos(_v072), 0.35, math.sin(_v072)])
            _v040.append(_v07e + _v0c7 * 0.04 + _v021 * 0.03)
            _v0b2 = float(_v0e4(_v024[_v0ad], _v024[_v0ad] + 0.12, _v0e7))
            _v0f1 = 0.45 + 0.55 * (0.5 + 0.5 * math.sin(_v0e7 * 4.5 - _v0ad * 0.7))
            _v074 = _v0b2 * _v0f1 + 1.2 * math.exp(-((_v0e7 - _v024[_v0ad] - 0.08) / 0.1) ** 2)
            _v002.append(np.tile(_v022[_v0ad] * (0.15 + 1.1 * _v074), (_v02e, 1)))
            _v00f.append(np.full(_v02e, 0.9 * _v074))
        _v073(np.concatenate(_v040), np.tile([0.0, 0.0, 1.0], (_v02d * _v02e, 1)), np.concatenate(_v002), 1.0, _v025, _v023, glow=np.concatenate(_v00f), kind=1)
    if _v0e7 > _v058:
        _v092 = (_v0e7 - _v058) / 0.6
        size = 0.17 * _v075(_v092)
        _v0e1 = (1 - float(_v0e4(_v058, _v058 + 1.0, _v0e7))) * 7.0
        _v048 = _v043.T @ _v0d3(0.35 * math.sin(_v0e7 * 0.8) + _v0e1, 0, 0)
        _v091 = 0.45 * (1 - float(_v0e4(_v058, _v058 + 0.6, _v0e7)))
        p = _v05c * size @ _v048.T + np.array([0, 1.14 + _v091, 0])
        glow = 0.45 + 0.15 * math.sin(_v0e7 * 3) + 1.2 * math.exp(-((_v0e7 - _v058 - 0.55) / 0.18) ** 2)
        _v073(p, _v05b @ _v048.T, _v059, 1.0, _v05e, _v05d, glow=glow)
    if 0.6 < _v0e7 < _v008:
        _v0f6 = 1.75 - (_v056 + _v0e7 * _v054) % 3.4
        _v0f5 = _v055 + 0.06 * np.sin(_v0e7 * 1.3 + _v052)
        fade = float(_v0e4(0.6, 1.6, _v0e7) * (1 - _v0e4(_v008 - 0.8, _v008, _v0e7)))
        _v0c8.append((np.stack([_v0f5, _v0f6, _v057], -1), np.tile([0.0, 0.0, 1.0], (_v031, 1)), _v051, np.ones(_v031), np.full(_v031, fade), np.zeros(_v031, bool), _v053, np.zeros(_v031), np.full(_v031, 2)))
    return _v0c8

def _v0cd(_v0e7):
    _v0c8 = _v0d9(_v0e7)
    if not _v0c8:
        return None
    _v0ca, _v0bf, col, ao, fade, _v09b, pid, glow, kind = [np.concatenate(_v0f5) for _v0f5 in zip(*_v0c8)]
    _v08c = _v0ca[:, 2]
    _v0bb = _v0bf[:, 2]
    _v0bf = np.where((_v0bb < 0)[:, None], -_v0bf, _v0bf)
    _v0bb = np.abs(_v0bb)
    _v08d = np.maximum(_v0bf @ _v01f, 0)
    _v0df = np.maximum(_v0bf @ _v019, 0) ** 22 * (kind == 0)
    _v0b4 = (0.25 + 0.95 * _v08d + 0.3 * (1 - _v0bb) ** 2) * (0.25 + 0.75 * ao) + 0.6 * glow
    _v08f = 0.55 + 0.45 * np.clip((_v08c + 0.8) / 1.6, 0, 1)
    _v0dd = (0.55 * _v0df * np.clip(ao, 0, 1))[:, None]
    _v0cf = (col * _v0b4[:, None] * 1.15 + _v0dd + 0.25 * glow[:, None]) * (_v08f * fade)[:, None]
    _v0b5 = np.clip((_v0b4 * (0.35 + 0.65 * col.max(1)) + 0.45 * _v0df * ao) * _v08f * fade, 0, 1)
    _v0bc = _v08c < _v003 - 0.12
    _v0ad = _v003 / np.maximum(_v003 - _v08c, 0.1)
    _v07e = np.floor((_v06e / 2 + _v0ca[:, 0] * _v0ad * _v04c) / _v08a).astype(int)
    _v0d6 = (_v005 - _v0ca[:, 1] * _v0ad * _v04c) / _v083
    _v0cc = np.floor(_v0d6).astype(int)
    _v0c2 = _v0bc & (_v07e >= 0) & (_v07e < _v004) & (_v0cc >= 0) & (_v0cc < _v047) & (fade > 0)
    _v0ab = np.nonzero(_v0c2)[0]
    _v0aa = _v0cc[_v0ab] * _v004 + _v07e[_v0ab]
    _v0c6 = np.argsort(-_v08c[_v0ab], kind='stable')
    _v0f3, _v099 = np.unique(_v0aa[_v0c6], return_index=True)
    _v0f4 = _v0ab[_v0c6[_v099]]
    _v0b8 = _v047 * _v004
    _v029, _v006, _v009 = (np.zeros(_v0b8), np.zeros((_v0b8, 3)), np.full(_v0b8, -3.0))
    _v00d, _v042, _v01a, _v070 = (np.zeros(_v0b8, bool), np.zeros(_v0b8, int), np.zeros(_v0b8, int), np.zeros(_v0b8, int))
    _v029[_v0f3], _v006[_v0f3], _v009[_v0f3] = (_v0b5[_v0f4], _v0cf[_v0f4], _v08c[_v0f4])
    _v00d[_v0f3], _v042[_v0f3], _v01a[_v0f3], _v070[_v0f3] = (_v09b[_v0f4], pid[_v0f4], kind[_v0f4], _v0d6[_v0f4] % 1 >= 0.5)
    _v0dc = (_v047, _v004)
    return (_v029.reshape(_v0dc), _v006.reshape(_v0dc + (3,)), _v009.reshape(_v0dc), _v00d.reshape(_v0dc), _v042.reshape(_v0dc), _v01a.reshape(_v0dc), _v070.reshape(_v0dc))

def _v095(_v098, _v007):
    _v00a = np.where(_v098, _v007, -3.0)
    _v00e = np.pad(_v00a, 1, constant_values=-3.0)
    _v0ba = [_v00e[1:-1, 2:], _v00e[1:-1, :-2], _v00e[2:, 1:-1], _v00e[:-2, 1:-1]]
    _v0ac = np.max([np.abs(_v00a - _v0b9) for _v0b9 in _v0ba], axis=0)
    _v094 = _v098 & (_v0ac > 0.28) & ((_v0ac > 1.8) | (_v00a >= np.max(_v0ba, axis=0)))
    _v0a6 = (_v00e[1:-1, 2:] - _v00e[1:-1, :-2]) / _v08a
    _v0a7 = (_v00e[2:, 1:-1] - _v00e[:-2, 1:-1]) / _v083
    _v072 = np.degrees(np.arctan2(-_v0a6, -_v0a7)) % 180
    _v093 = np.select([(_v072 < 22.5) | (_v072 >= 157.5), _v072 < 67.5, _v072 < 112.5], ['-', '/', '|'], '\\')
    return (_v094, _v093)
_v062 = ('##### ##### #####  ###  #   #', '  #     #     #   #   # ##  #', '  #     #     #   #   # ##  #', '  #     #     #   ##### # # #', '  #     #     #   #   # #  ##', '  #     #     #   #   # #  ##', '  #   #####   #   #   # #   #')

def _v07c():
    _v078 = 2.5
    _v089 = len(_v062[0])
    _v079 = min(1.25 * round(2 * _v083 / _v08a), (_v004 - 4) / _v089)
    _v0b0 = (_v004 - round(_v089 * _v079)) // 2
    _v0ee = int(_v005 / _v083) - round(len(_v062) * _v078) // 2
    _v081 = []
    for _v0cc, _v0b1 in enumerate(_v062):
        for _v07e, _v0b7 in enumerate(_v0b1):
            if _v0b7 == ' ':
                continue
            for _v0f6 in range(round(_v0cc * _v078), round((_v0cc + 1) * _v078)):
                for _v0f5 in range(round(_v07e * _v079), round((_v07e + 1) * _v079)):
                    if (3 * _v0f5 + 7 * _v0f6) % 17 == 0:
                        _v084, _v087 = ('*', (255, 202, 84))
                    elif (_v0f5 + 2 * _v0f6) % 12 < 5:
                        _v084, _v087 = ('#', (218, 48, 62))
                    else:
                        _v084, _v087 = ('+', (247, 235, 206))
                    _v08b = 0.35 * _v07e / len(_v0b1) + 0.18 * math.sin(_v0f5 * 1.7 + _v0f6) ** 2
                    _v081.append((_v0b0 + _v0f5, _v0ee + _v0f6, _v084, _v087, _v08b))
    return _v081
_v063 = _v07c()

def _v0ed(_v0e7):
    _v096 = _v0e7 - _v001
    fade = 1 - float(_v0e4(_v008 - 0.55, _v008, _v0e7))
    for _v0f5, _v0f6, _v084, _v087, _v08b in _v063:
        _v0cb = min(1.0, max(0.0, (_v096 - _v08b) / 1.1))
        if _v0cb == 0:
            continue
        _v090 = (1 - _v0cb) ** 2
        col = _v0f5 + round((_v004 // 2 - _v0f5) * _v090)
        _v0d4 = _v0f6 + round((int(_v005 / _v083) - _v0f6 + 5 * math.sin(_v0f5 + _v0f6)) * _v090)
        _v07a = round(15 * _v0cb * fade) / 15
        _v0cf = tuple((round(v * _v07a) for v in _v087))
        yield (_v084 if _v0cb > 0.7 else '.', col, _v0d4, _v0cf)

def _v0ea(_v0e7, _v0a1):
    _v0d4 = int(_v005 / _v083)
    _v0c7 = []
    _v076 = _v0e7 * 2.2 % 1 < 0.55
    _v07f = _v004 // 2 - len(_v06c) // 2
    if _v0e7 < 0.3:
        if _v076:
            _v0c7.append(('_', _v004 // 2, _v0d4, (220, 255, 225)))
    elif _v0e7 < 0.9:
        _v0b8 = int((_v0e7 - 0.3) / 0.5 * len(_v06c)) + 1
        for _v0a9, _v07e in enumerate(_v06c[:_v0b8] + '_'):
            _v0c7.append((_v07e, _v07f + _v0a9, _v0d4, (220, 255, 225)))
    elif _v0e7 < 1.3:
        _v097 = 1 - (_v0e7 - 0.9) / 0.4
        for _v0a9, _v07e in enumerate(_v06c):
            if _v0a1.random() < 0.6:
                _v07e = _v010[_v0a1.integers(len(_v010))]
            if _v0a1.random() < _v097:
                v = int(255 * _v097)
                _v0c7.append((_v07e, _v07f + _v0a9, _v0d4, (int(v * 0.55), v, int(v * 0.65))))
    elif _v0e7 > _v001:
        _v0c7.extend(_v0ed(_v0e7))
    return _v0c7
_v0a4 = {}

def _v0a3(_v07e, _v0cf):
    _v0af = (_v07e, _v0cf)
    _v0d7 = _v0a4.get(_v0af)
    if _v0d7 is None:
        _v0d7 = _v0a4[_v0af] = _v09c.render(_v07e, True, _v0cf)
    return _v0d7

def _v0b6():
    _v0a1 = np.random.default_rng(5)
    _v09a = np.full((_v047, _v004), np.inf)
    _v0e5 = time.perf_counter()
    _v09d = 0
    _v086 = pygame.time.Clock()
    while True:
        for _v092 in pygame.event.get():
            if _v092.type == pygame.QUIT or (_v092.type == pygame.KEYDOWN and _v092.key == pygame.K_ESCAPE):
                pygame.quit()
                return
        _v0e7 = _v09d / _v00c if _v046 else time.perf_counter() - _v0e5
        if _v0e7 >= _v008:
            pygame.quit()
            return
        _v0da.fill(_v000)
        _v077 = []
        _v0ce = _v0cd(_v0e7)
        if _v0ce is not None:
            _v029, _v006, _v009, _v00d, _v042, _v01a, _v070 = _v0ce
            _v098 = _v029 > 0.03
            _v094, _v093 = _v095(_v098 & ((_v01a == 0) | (_v01a == 1)), _v009)
            _v094 &= ~_v00d & (_v01a == 0)
            _v085 = _v045[np.clip((_v029 * (len(_v044) - 1)).astype(int), 0, len(_v044) - 1)]
            _v085 = np.where(_v029 > 0.86, _v02b, _v085)
            _v085 = np.where(_v094, _v093, _v085)
            _v085 = np.where(_v00d, _v01b[_v042 % len(_v01b)], _v085)
            _v085 = np.where((_v01a == 1) & ~_v00d, _v01e[(_v029 > 0.5).astype(int)], _v085)
            _v085 = np.where(_v01a == 2, _v04e[_v042 % len(_v04e), _v070], _v085)
            _v088 = np.where(_v094[..., None], _v006 * 1.25 + np.array([0.06, 0.14, 0.08]), _v006)
            if _v0e7 < _v058 + 0.6:
                _v09a[_v098 & np.isinf(_v09a)] = _v0e7
                _v09a[~_v098] = np.inf
                _v0a2 = _v098 & ~_v00d & (_v01a != 2) & (_v0e7 - _v09a < _v04d)
                _v088 = np.where(_v0a2[..., None], _v088 * 0.5 + 0.45, _v088)
            else:
                _v0a2 = np.zeros_like(_v098)
            _v088 = (np.clip(_v088, 0, 1) * 255 // 10 * 10).astype(int)
            for _v0d5, _v080 in zip(*(_v072.tolist() for _v072 in np.nonzero(_v098))):
                _v07e = _v010[_v0a1.integers(len(_v010))] if _v0a2[_v0d5, _v080] else str(_v085[_v0d5, _v080])
                _v0cf = tuple(_v088[_v0d5, _v080].tolist())
                if _v07e == ' ' or _v0cf == (0, 0, 0):
                    continue
                _v077.append((_v0a3(_v07e, _v0cf), (_v080 * _v08a, _v0d5 * _v083)))
        for _v07e, _v080, _v0d5, _v0cf in _v0ea(_v0e7, _v0a1):
            _v077.append((_v0a3(_v07e, _v0cf), (_v080 * _v08a, _v0d5 * _v083)))
        _v0da.blits(_v077, doreturn=False)
        for _v08e in (5, 18):
            _v0de = pygame.transform.smoothscale(_v0da, (_v06e // _v08e, _v018 // _v08e))
            _v0da.blit(pygame.transform.smoothscale(_v0de, (_v06e, _v018)), (0, 0), special_flags=pygame.BLEND_ADD)
        pygame.display.flip()
        if _v046:
            pygame.image.save(_v0da, f'{_v037}/f_{_v09d:04d}.png')
        else:
            _v086.tick(60)
        _v09d += 1
if __name__ == '__main__':
    _v0b6()
