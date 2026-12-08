from __future__ import annotations

from .constants import *
from .identified import Identified
from .property import URIProperty, FloatProperty

from rdflib import URIRef

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import URIList


class Measurement(Identified):
    """The purpose of the Measure class is to link a numerical value
    to a unit of measure."""

    value: float | None
    unit: str | None
    types: URIList

    def __init__(
        self,
        uri: str = URIRef('example'),
        value: float = 0.0,
        unit: str = '',
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(OM_MEASURE, uri, version)
        setattr(self, "value", FloatProperty(self, OM_HAS_NUMERICAL_VALUE, '1', '1', [], value))
        setattr(self, "unit", URIProperty(self, OM_HAS_UNIT, '1', '1', [], unit))
        setattr(self, "types", URIProperty(self, SBOL_TYPES, '0', '*', []))

    def addType(self, new_type: str) -> None:
        val = self.types
        val.append(new_type)
        self.types = val

    def removeType(self, index: int = 0) -> None:
        val = self.types
        del val[index]
        self.types = val
