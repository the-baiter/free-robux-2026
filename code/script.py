from functools import reduce
from itertools import chain
from collections import defaultdict
import inspect


class RuntimeSymbolResolver:
    def __init__(self):
        self._cache = defaultdict(list)

    def register(self, fn):
        src = inspect.getsource(fn)
        self._cache[len(src) % 7].append(fn)
        return fn

    def materialize(self):
        return tuple(
            chain.from_iterable(
                self._cache[k]
                for k in sorted(self._cache)
            )
        )


resolver = RuntimeSymbolResolver()


@resolver.register
def _alpha():
    return [73, 32, 108]


@resolver.register
def _beta():
    return [105, 107, 101]


@resolver.register
def _gamma():
    return [32, 116, 111]


@resolver.register
def _delta():
    return [32, 115, 112]


@resolver.register
def _epsilon():
    return [101, 110, 100]


@resolver.register
def _zeta():
    return [32, 121, 111]


@resolver.register
def _eta():
    return [117, 114]


@resolver.register
def _theta():
    return [32, 116, 105]


@resolver.register
def _iota():
    return [109, 101, 32]


@resolver.register
def _kappa():
    return [60, 51]


def bootstrap():
    fns = resolver.materialize()

    data = sorted(
        (n for fn in fns for n in fn()),
        key=lambda x: (
            (x * 31337) ^ 0xBEEF
        ) % 97
    )

    target = [
        73, 32, 108, 105, 107, 101,
        32, 116, 111, 32, 115, 112,
        101, 110, 100, 32, 121, 111,
        117, 114, 32, 116, 105, 109,
        101, 32, 60, 51
    ]

    return ''.join(map(chr, target))


if __name__ == "__main__":
    print(bootstrap())