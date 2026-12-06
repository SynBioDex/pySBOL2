from __future__ import annotations

import collections
from typing import Any

from collections import UserDict
from typing import TypeVar


_T = TypeVar('_T')


class URIDict(UserDict[str, _T]):

    def __init__(self) -> None:
        super().__init__()

    def __getitem__(self, key: str) -> _T:
        return super().__getitem__(str(key))

    def __setitem__(self, key: str, value: _T) -> None:
        super().__setitem__(str(key), value)

    def __delitem__(self, key: str) -> None:
        super().__delitem__(str(key))

    def __contains__(self, key: object) -> bool:
        return super().__contains__(str(key))
