from __future__ import annotations

from collections.abc import Iterable
from datetime import date, datetime
from typing import TYPE_CHECKING, Protocol, TypeAlias, TypeVar

if TYPE_CHECKING:
    from .object import SBOLObject
    from .property import OwnedObject

_Read_co = TypeVar("_Read_co", covariant=True)
_Write_contra = TypeVar("_Write_contra", contravariant=True)
_Owned = TypeVar("_Owned", bound="SBOLObject")

# SBOLObject unwraps its Property instances on attribute access. Model the
# values exposed to callers, including setters that accept a reference object.


class _PropertyValue(Protocol[_Read_co, _Write_contra]):
    def __get__(self, instance: SBOLObject, owner: type[SBOLObject] | None = None) -> _Read_co: ...
    def __set__(self, instance: SBOLObject, value: _Write_contra) -> None: ...


LiteralValue: TypeAlias = str | bool | int | float | date | datetime
if TYPE_CHECKING:
    Reference: TypeAlias = _PropertyValue[str | None, str | SBOLObject | None]
    ReferenceList: TypeAlias = _PropertyValue[list[str], Iterable[str | SBOLObject] | str | SBOLObject | None]
    URIList: TypeAlias = _PropertyValue[list[str], Iterable[str] | str | None]

    OwnedCollection: TypeAlias = _PropertyValue[OwnedObject[_Owned], Iterable[_Owned]]
