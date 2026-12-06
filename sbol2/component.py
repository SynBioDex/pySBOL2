from __future__ import annotations

from rdflib import URIRef

from .constants import *
from .identified import Identified
from .location import OwnedLocation
from .mapsto import MapsTo
from .measurement import Measurement
from .property import URIProperty, OwnedObject, ReferencedObject

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import OwnedCollection, Reference, URIList
    from typing import Never


class ComponentInstance(Identified):
    definition: Reference
    access: str | None
    mapsTos: OwnedCollection[MapsTo]
    measurements: OwnedCollection[Measurement]

    def __init__(self, type_uri: str, uri: str, definition: str, access: str, version: str) -> None:
        super().__init__(type_uri, uri, version)
        setattr(
            self, "definition",
            ReferencedObject(
                self,
                SBOL_DEFINITION,
                SBOL_COMPONENT_DEFINITION,
                '1',
                '1',
                [],
                definition,
            ),
        )
        setattr(self, "access", URIProperty(self, SBOL_ACCESS, '0', '1', [], access))
        setattr(self, "mapsTos", OwnedObject(self, SBOL_MAPS_TOS, MapsTo, '0', '*', []))
        setattr(self, "measurements", OwnedObject(self, SBOL_MEASUREMENTS, Measurement, '0', '*', []))


class Component(ComponentInstance):
    roles: URIList
    roleIntegration: str | None
    sourceLocations: OwnedLocation

    def __init__(
        self,
        uri: str = URIRef('example'),
        definition: str = '',
        access: str = SBOL_ACCESS_PUBLIC,
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(SBOL_COMPONENT, uri, definition, access, version)
        setattr(
            self, "roles", URIProperty(self, SBOL_ROLES, '0', '*', [Component._role_set_role_integration]),
        )
        setattr(self, "roleIntegration", URIProperty(self, SBOL_ROLE_INTEGRATION, '0', '1', []))
        setattr(self, "sourceLocations", OwnedLocation(self, SBOL_SOURCE_LOCATIONS, '0', '*'))

    def addRole(self, new_role: str) -> None:
        val = self.roles
        val.append(new_role)
        self.roles = val

    def removeRole(self, index: int = 0) -> None:
        val = self.roles
        del val[index]
        self.roles = val

    @staticmethod
    def _role_set_role_integration(sbol_obj, arg):
        """SBOL 2.3.0 says that if a Component has roles then it
        MUST specify a roleIntegration.
        """
        if not isinstance(sbol_obj, Component):
            raise TypeError('{!r} is not of type Component'.format(sbol_obj))
        if arg:
            if not sbol_obj.roleIntegration:
                # If roles are specified and no roleIntegration is present
                # default to mergeRoles
                sbol_obj.roleIntegration = SBOL_ROLE_INTEGRATION_MERGE


class FunctionalComponent(ComponentInstance):
    direction: str | None

    def __init__(
        self,
        uri: str = URIRef('example'),
        definition: str = '',
        access: str = SBOL_ACCESS_PUBLIC,
        direction: str = SBOL_DIRECTION_NONE,
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(SBOL_FUNCTIONAL_COMPONENT, uri,
                         definition, access, version)
        setattr(self, "direction", URIProperty(self, SBOL_DIRECTION, '1', '1', [], direction))

    def connect(self, interface_component: FunctionalComponent) -> None:
        raise NotImplementedError("Not yet implemented")

    def mask(self, masked_component: FunctionalComponent) -> None:
        raise NotImplementedError("Not yet implemented")

    def override(selfself, masked_component: FunctionalComponent) -> None:
        raise NotImplementedError("Not yet implemented")

    def isMasked(self) -> Never:
        raise NotImplementedError("Not yet implemented")
