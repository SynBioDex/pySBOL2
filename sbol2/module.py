from __future__ import annotations

from .constants import *
from .identified import Identified
from .mapsto import MapsTo
from .measurement import Measurement
from .property import OwnedObject, ReferencedObject

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import OwnedCollection, Reference


class Module(Identified):
    definition: Reference
    mapsTos: OwnedCollection[MapsTo]
    measurements: OwnedCollection[Measurement]

    def __init__(
        self,
        uri: str = 'example',
        *,
        definition: str = '',
        version: str = VERSION_STRING,
        type_uri: str = SBOL_MODULE,
    ) -> None:
        super().__init__(type_uri, uri, version)
        setattr(
            self, "definition",
            ReferencedObject(
                self,
                SBOL_DEFINITION,
                SBOL_MODULE_DEFINITION,
                '1',
                '1',
                [],
                definition,
            ),
        )
        setattr(self, "mapsTos", OwnedObject(self, SBOL_MAPS_TOS, MapsTo, '0', '*', []))
        setattr(self, "measurements", OwnedObject(self, SBOL_MEASUREMENTS, Measurement, '0', '*', []))
