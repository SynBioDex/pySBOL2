from __future__ import annotations

from .constants import *
from .component import FunctionalComponent
from .identified import Identified
from .measurement import Measurement
from .participation import Participation
from .property import OwnedObject
from .property import URIProperty
from . import validation

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import OwnedCollection, URIList


class Interaction(Identified):
    functionalComponents: OwnedCollection[FunctionalComponent]
    types: URIList
    participations: OwnedCollection[Participation]
    measurements: OwnedCollection[Measurement]

    def __init__(
        self,
        uri: str = 'example',
        interaction_type: str = SBO_INTERACTION,
        *,
        type_uri: str = SBOL_INTERACTION,
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(type_uri=type_uri, uri=uri, version=version)
        setattr(
            self, "functionalComponents",
            OwnedObject(
                self,
                SBOL_FUNCTIONAL_COMPONENTS,
                FunctionalComponent,
                '0',
                '*',
                [validation.libsbol_rule_18],
            ),
        )
        setattr(self, "types", URIProperty(self, SBOL_TYPES, '1', '*', [], interaction_type))
        setattr(self, "participations", OwnedObject(self, SBOL_PARTICIPATIONS, Participation, '0', '*', []))
        setattr(self, "measurements", OwnedObject(self, SBOL_MEASUREMENTS, Measurement, '0', '*', []))
