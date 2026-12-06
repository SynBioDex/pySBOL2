from __future__ import annotations

from rdflib import URIRef

from .constants import *
from .identified import Identified
from .measurement import Measurement
from .property import URIProperty, ReferencedObject, OwnedObject

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import OwnedCollection, Reference, URIList
    from .component import FunctionalComponent
    from .object import SBOLObject


class Participation(Identified):

    roles: URIList
    participant: Reference
    measurements: OwnedCollection[Measurement]

    def __init__(
        self,
        type_uri: str = SBOL_PARTICIPATION,
        uri: str = URIRef('example'),
        participant: str | SBOLObject = '',
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(type_uri, uri, version)
        setattr(self, "roles", URIProperty(self, SBOL_ROLES, '0', '*', []))
        setattr(
            self, "participant",
            ReferencedObject(
                self,
                SBOL_PARTICIPANT,
                SBOL_FUNCTIONAL_COMPONENT,
                '1',
                '1',
                [],
                participant,
            ),
        )
        setattr(self, "measurements", OwnedObject(self, SBOL_MEASUREMENTS, Measurement, '0', '*', []))

    def addRole(self, new_role: str) -> None:
        val = self.roles
        val.append(new_role)
        self.roles = val

    def removeRole(self, index: int = 0) -> None:
        val = self.roles
        del val[index]
        self.roles = val

    def define(self, species: FunctionalComponent, role: str = '') -> None:
        raise NotImplementedError('Not yet implemented')
